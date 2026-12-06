# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0 plain HttpCase does not set
# up ``cls.env`` in ``setUpClass``, so fixtures written there would fail
# with AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolTalentDevelopment(HttpSavepointCase):
    """Tour test for the Competitions smart button of the talent development."""

    @classmethod
    def _run_transition(cls, record, method):
        """Advance a fixture record through one workflow method.

        The policy fields guarding each button are computed against
        the state written by the previous transition, so the cache is
        dropped before every call.

        :param record: the record to advance
        :param method: name of the workflow method, e.g. ``"action_confirm"``
        """
        record.invalidate_cache()
        getattr(record.with_user(cls.admin), method)()
        record.invalidate_cache()

    @classmethod
    def setUpClass(cls):
        """Create an open talent development with one linked competition.

        Pre-Condition of ``12-view-competitions.md``: an open talent
        development that a competition participant names. The number of
        the development is replaced by a fixed text so the tour can pick
        the row by name, and the competition level carries a unique name
        shown in the competition list. Both records are owned by the
        admin user explicitly, because ``cls.env`` runs as superuser and
        the internal user record rule would hide them from the tour.
        """
        super().setUpClass()
        env = cls.env
        cls.admin = env.ref("base.user_admin")
        grade_type = env["school_grade_type"].create(
            {"name": "TOUR STDC Grade Type", "code": "TOURSTDCGT"}
        )
        school = env["school"].create(
            {
                "name": "TOUR STDC School",
                "code": "TOURSTDCSC",
                "grade_type_id": grade_type.id,
            }
        )
        year = env["school_academic_year"].create(
            {
                "name": "TOUR STDC Year",
                "code": "TOURSTDCAY",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        contact = env["res.partner"].create({"name": "TOUR STDC Student Contact"})
        student = env["school_student"].create(
            {
                "name": "TOUR STDC Student",
                "code": "TOURSTDCST",
                "contact_id": contact.id,
                "school_id": school.id,
            }
        )
        coach = env["res.partner"].create({"name": "TOUR STDC Coach"})
        program = env["school_talent_program"].create(
            {
                "name": "TOUR STDC Program",
                "code": "TOURSTDCPR",
                "school_id": school.id,
                "talent_type": "academic",
                "field_area": "Mathematics olympiad",
            }
        )
        development = env["school_talent_development"].create(
            {
                "program_id": program.id,
                "academic_year_id": year.id,
                "date_start": "2026-07-01",
                "date_end": "2026-12-31",
                "user_id": cls.admin.id,
            }
        )
        env["school_talent_development_coach"].create(
            {"development_id": development.id, "coach_partner_id": coach.id}
        )
        env["school_talent_development_participant"].create(
            {"development_id": development.id, "student_id": student.id}
        )
        cls._run_transition(development, "action_confirm")
        cls._run_transition(development, "action_approve_approval")
        development.write({"name": "TOUR STDC Development"})
        level = env["school_competition_level"].create(
            {"name": "TOUR STDC Level", "code": "TOURSTDCLV"}
        )
        env["school_competition"].create(
            {
                "school_id": school.id,
                "talent_type": "academic",
                "level_id": level.id,
                "user_id": cls.admin.id,
                "participant_ids": [
                    (
                        0,
                        0,
                        {
                            "student_id": student.id,
                            "talent_development_id": development.id,
                        },
                    )
                ],
            }
        )

    def test_view_competitions(self):
        """Run the view competitions tour for the talent development.

        IK: docs/school_talent_development/12-view-competitions.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_competition_development_view_competitions",
            login="admin",
        )
