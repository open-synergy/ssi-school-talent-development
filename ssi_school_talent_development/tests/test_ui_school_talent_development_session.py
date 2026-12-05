# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolTalentDevelopmentSession(HttpSavepointCase):
    """Tour tests for the training session work instructions."""

    @classmethod
    def _run_transition(cls, record, method, *args):
        """Advance a fixture record through one workflow method.

        The policy fields guarding each button are computed against
        the state written by the previous transition, so the cache is
        dropped before every call.

        :param record: the record to advance
        :param method: name of the workflow method, e.g. ``"action_confirm"``
        :param args: positional arguments of the method
        """
        record.invalidate_cache()
        getattr(record.with_user(cls.admin), method)(*args)
        record.invalidate_cache()

    @classmethod
    def _create_open_development(cls):
        """Create the open talent development the sessions belong to.

        The development has a coach and one participant. Its number is
        replaced by a fixed text so the tour can pick it by name.

        :return: the ``school_talent_development``, in open state
        """
        env = cls.env
        grade_type = env["school_grade_type"].create(
            {"name": "TOUR STS Grade Type", "code": "TOURSTSGT"}
        )
        school = env["school"].create(
            {
                "name": "TOUR STS School",
                "code": "TOURSTSSC",
                "grade_type_id": grade_type.id,
            }
        )
        year = env["school_academic_year"].create(
            {
                "name": "TOUR STS Year",
                "code": "TOURSTSAY",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        term = env["school_academic_term"].create(
            {
                "name": "TOUR STS Term",
                "code": "TOURSTSTM",
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "year_id": year.id,
                "enrollment_state": "open",
            }
        )
        grade = env["school_grade"].create(
            {"name": "TOUR STS Grade", "code": "TOURSTSGR", "type_id": grade_type.id}
        )
        grade_class = env["school_grade_class"].create(
            {
                "name": "TOUR STS Class",
                "code": "TOURSTSCL",
                "school_id": school.id,
                "grade_id": grade.id,
            }
        )
        homeroom = env["school_homeroom"].create(
            {
                "academic_year_id": year.id,
                "academic_term_id": term.id,
                "school_id": school.id,
                "grade_id": grade.id,
                "grade_class_id": grade_class.id,
            }
        )
        home = env["res.partner"].create({"name": "TOUR STS Teacher Home"})
        employee = env["hr.employee"].create(
            {
                "name": "TOUR STS Teacher Employee",
                "company_id": env.ref("base.main_company").id,
                "address_home_id": home.id,
            }
        )
        teacher = env["school_teacher"].create(
            {
                "name": "TOUR STS Teacher",
                "code": "TOURSTSTC",
                "employee_id": employee.id,
            }
        )
        contact = env["res.partner"].create({"name": "TOUR STS Student Contact"})
        student = env["school_student"].create(
            {
                "name": "TOUR STS Student",
                "code": "TOURSTSST",
                "contact_id": contact.id,
                "school_id": school.id,
            }
        )
        enrollment = env["school_enrollment"].create(
            {
                "academic_year_id": year.id,
                "academic_term_id": term.id,
                "school_id": school.id,
                "grade_id": grade.id,
                "grade_class_id": grade_class.id,
                "homeroom_id": homeroom.id,
                "student_id": student.id,
                "currency_id": env.company.currency_id.id,
            }
        )
        cls._run_transition(enrollment, "action_confirm")
        cls._run_transition(enrollment, "action_approve_approval")
        program = env["school_talent_program"].create(
            {
                "name": "TOUR STS Program",
                "code": "TOURSTSPR",
                "school_id": school.id,
                "talent_type": "academic",
                "field_area": "Mathematics olympiad",
                "default_teacher_ids": [(6, 0, [teacher.id])],
            }
        )
        development = env["school_talent_development"].create(
            {
                "program_id": program.id,
                "academic_year_id": year.id,
                "academic_term_id": term.id,
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "user_id": cls.admin.id,
            }
        )
        env["school_talent_development_coach"].create(
            {"development_id": development.id, "teacher_id": teacher.id}
        )
        env["school_talent_development_participant"].create(
            {"development_id": development.id, "student_id": student.id}
        )
        cls._run_transition(development, "action_confirm")
        cls._run_transition(development, "action_approve_approval")
        development.write({"name": "TOUR STS Development"})
        return development

    @classmethod
    def _create_session(cls, topic, with_attendance=False):
        """Create one draft session for a single tour.

        :param topic: unique topic, used by the tour to find the row
        :param with_attendance: add an attendance line for the participant
        :return: the new ``school_talent_development_session``, in draft
        """
        env = cls.env
        session = env["school_talent_development_session"].create(
            {
                "development_id": cls.development.id,
                "topic": topic,
                "date": "2026-08-01",
                "time_start": 8.0,
                "time_end": 10.0,
                "user_id": cls.admin.id,
            }
        )
        if with_attendance:
            env["school_talent_development_session_attendance"].create(
                {
                    "session_id": session.id,
                    "participant_id": cls.development.participant_ids[0].id,
                    "attendance_state": "present",
                }
            )
        return session

    @classmethod
    def setUpClass(cls):
        """Create the open talent development and one session per tour.

        ``base.user_admin`` belongs to the validator group of the
        module, so it can run every tour below. Each session has its
        own topic and an explicit ``user_id``; the talent development
        is shared because no tour changes it.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")

        # Pre-Condition 01-create.md: an open talent development with
        # a coach and a participant, and no session yet.
        cls.development = cls._create_open_development()

        # Pre-Condition 02-edit.md: Draft, with one attendance line.
        cls._create_session("TOUR Edit Topic", with_attendance=True)

        # Pre-Condition 03-delete.md: Draft, number still "/".
        cls._create_session("TOUR Delete Topic")

        # Pre-Condition 04-load-participants.md: Draft, no line yet.
        cls._create_session("TOUR Load Topic")

        # Pre-Condition 05-done.md: Draft.
        cls._create_session("TOUR Done Topic")

        # Pre-Condition 06-cancel.md: Draft, and a global reason the
        # wizard lists whatever the demo data holds.
        cls.cancel_reason = (
            cls.env["base.cancel_reason"]
            .with_user(cls.admin)
            .create(
                {
                    "name": "TOUR STS Cancel Reason",
                    "code": "TOURSTSCR",
                    "global_use": True,
                }
            )
        )
        cls._create_session("TOUR Cancel Topic")

        # Pre-Condition 07-restart.md: Cancelled.
        restart = cls._create_session("TOUR Restart Topic")
        cls._run_transition(restart, "action_cancel", cls.cancel_reason)

    def test_create(self):
        """Run the create tour for the training session.

        IK: docs/school_talent_development_session/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_session_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour for the training session.

        IK: docs/school_talent_development_session/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_session_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour for the training session.

        IK: docs/school_talent_development_session/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_session_delete",
            login="admin",
        )

    def test_load_participants(self):
        """Run the load participants tour for the training session.

        IK: docs/school_talent_development_session/04-load-participants.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_session_load_participants",
            login="admin",
        )

    def test_done(self):
        """Run the finish tour for the training session.

        IK: docs/school_talent_development_session/05-done.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_session_done",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour for the training session.

        IK: docs/school_talent_development_session/06-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_session_cancel",
            login="admin",
        )

    def test_restart(self):
        """Run the restart tour for the training session.

        IK: docs/school_talent_development_session/07-restart.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_session_restart",
            login="admin",
        )
