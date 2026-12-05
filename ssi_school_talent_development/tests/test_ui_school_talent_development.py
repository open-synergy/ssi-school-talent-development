# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolTalentDevelopment(HttpSavepointCase):
    """Tour tests for the ``school_talent_development`` instructions."""

    @classmethod
    def _create_program(cls, label):
        """Create the talent program of one scenario.

        :param label: short scenario name, e.g. ``"Confirm"``
        :return: the new ``school_talent_program``
        """
        return cls.env["school_talent_program"].create(
            {
                "name": "TOUR %s Program" % label,
                "code": "TOURSTDPR%s" % label.upper(),
                "school_id": cls.school.id,
                "talent_type": "academic",
                "field_area": "TOUR %s Field" % label,
            }
        )

    @classmethod
    def _create_development(cls, label):
        """Create one draft development with a coach and a participant.

        Every development gets its own program, so that the row of the
        list is found by the program name.

        :param label: short scenario name, e.g. ``"Confirm"``
        :return: the new ``school_talent_development``, in draft
        """
        program = cls._create_program(label)
        development = cls.env["school_talent_development"].create(
            {
                "program_id": program.id,
                "academic_year_id": cls.year.id,
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "user_id": cls.admin.id,
            }
        )
        cls.env["school_talent_development_coach"].create(
            {"development_id": development.id, "teacher_id": cls.teacher.id}
        )
        cls.env["school_talent_development_participant"].create(
            {"development_id": development.id, "student_id": cls.student.id}
        )
        return development

    @classmethod
    def _run_transition(cls, development, method):
        """Advance a fixture development through one workflow method.

        The policy fields guarding each button are computed from
        ``policy.template`` against the state written by the previous
        transition, so the cache is dropped before every call.

        :param development: the ``school_talent_development`` to advance
        :param method: name of the workflow method, e.g.
            ``"action_confirm"``
        """
        development.invalidate_cache()
        getattr(development.with_user(cls.admin), method)()
        development.invalidate_cache()

    @classmethod
    def setUpClass(cls):
        """Create the master data and one development per tour.

        ``base.user_admin`` belongs to the validator group of
        ``school_talent_development``, so it can run every tour below
        and sees every fixture. Each development gets an explicit
        ``user_id`` and its own program.
        """
        super().setUpClass()
        env = cls.env
        cls.admin = env.ref("base.user_admin")

        # Pre-Condition 01-create.md: the school, the academic year, the
        # teacher, the student and the program the tour picks exist.
        grade_type = env["school_grade_type"].create(
            {"name": "TOUR STD Grade Type", "code": "TOURSTDGT"}
        )
        cls.school = env["school"].create(
            {
                "name": "TOUR STD School",
                "code": "TOURSTDSC",
                "grade_type_id": grade_type.id,
            }
        )
        cls.year = env["school_academic_year"].create(
            {
                "name": "TOUR STD Year",
                "code": "TOURSTDAY",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        teacher_home = env["res.partner"].create({"name": "TOUR STD Teacher Home"})
        employee = env["hr.employee"].create(
            {
                "name": "TOUR STD Teacher Employee",
                "company_id": env.ref("base.main_company").id,
                "address_home_id": teacher_home.id,
            }
        )
        cls.teacher = env["school_teacher"].create(
            {
                "name": "TOUR STD Teacher",
                "code": "TOURSTDTC",
                "employee_id": employee.id,
            }
        )
        student_contact = env["res.partner"].create({"name": "TOUR STD Contact"})
        cls.student = env["school_student"].create(
            {
                "name": "TOUR STD Student",
                "code": "TOURSTDST",
                "contact_id": student_contact.id,
                "school_id": cls.school.id,
            }
        )
        cls._create_program("Create")

        # Pre-Condition 02-edit.md, 03-delete.md, 04-confirm.md and
        # 09-cancel.md: Draft, with a coach and a participant.
        cls._create_development("Edit")
        cls._create_development("Delete")
        cls._create_development("Confirm")
        cls._create_development("Cancel")

        # Pre-Condition 05-approve.md, 06-reject.md and
        # 11-restart-approval.md: Waiting for Approval, with ``admin``
        # among the active approvers.
        for label in ("Approve", "Reject", "Reapprove"):
            development = cls._create_development(label)
            cls._run_transition(development, "action_confirm")

        # Pre-Condition 07-finish.md and 08-terminate.md: On Progress,
        # reached by approving a confirmed development.
        for label in ("Finish", "Terminate"):
            development = cls._create_development(label)
            cls._run_transition(development, "action_confirm")
            cls._run_transition(development, "action_approve_approval")

        # Pre-Condition 10-restart.md: Rejected.
        restart = cls._create_development("Restart")
        cls._run_transition(restart, "action_confirm")
        cls._run_transition(restart, "action_reject_approval")

        # Pre-Condition 09-cancel.md: a reason exists and is global, so
        # the wizard lists it whatever the demo data holds.
        cls.cancel_reason = (
            env["base.cancel_reason"]
            .with_user(cls.admin)
            .create(
                {
                    "name": "Tour STD Cancel Reason",
                    "code": "TOURSTDCR",
                    "global_use": True,
                }
            )
        )

        # Pre-Condition 08-terminate.md: the same for the termination
        # reason the wizard offers.
        cls.terminate_reason = (
            env["base.terminate_reason"]
            .with_user(cls.admin)
            .create(
                {
                    "name": "Tour STD Terminate Reason",
                    "code": "TOURSTDTR",
                    "global_use": True,
                }
            )
        )

    def test_create(self):
        """Run the create tour for ``school_talent_development``.

        IK: docs/school_talent_development/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour for ``school_talent_development``.

        IK: docs/school_talent_development/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour for ``school_talent_development``.

        IK: docs/school_talent_development/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_delete",
            login="admin",
        )

    def test_confirm(self):
        """Run the confirm tour for ``school_talent_development``.

        IK: docs/school_talent_development/04-confirm.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_confirm",
            login="admin",
        )

    def test_approve(self):
        """Run the approve tour for ``school_talent_development``.

        IK: docs/school_talent_development/05-approve.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_approve",
            login="admin",
        )

    def test_reject(self):
        """Run the reject tour for ``school_talent_development``.

        IK: docs/school_talent_development/06-reject.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_reject",
            login="admin",
        )

    def test_finish(self):
        """Run the finish tour for ``school_talent_development``.

        IK: docs/school_talent_development/07-finish.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_finish",
            login="admin",
        )

    def test_terminate(self):
        """Run the terminate tour for ``school_talent_development``.

        IK: docs/school_talent_development/08-terminate.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_terminate",
            login="admin",
        )

    def test_cancel(self):
        """Run the cancel tour for ``school_talent_development``.

        IK: docs/school_talent_development/09-cancel.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_cancel",
            login="admin",
        )

    def test_restart(self):
        """Run the restart tour for ``school_talent_development``.

        IK: docs/school_talent_development/10-restart.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_restart",
            login="admin",
        )

    def test_restart_approval(self):
        """Run the restart approval tour for the talent development.

        IK: docs/school_talent_development/11-restart-approval.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_development_restart_approval",
            login="admin",
        )
