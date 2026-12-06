# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolTalentDevelopmentCompetition(YamlTransactionCase):
    """Cover the link between competition participants and talent development.

    The YAML scenarios cover the optional link, the constraints on the
    student and the school, the competitions listed by the talent
    development and the competition that stays valid without a link.
    """

    def test_school_talent_development_competition(self):
        """Run every competition link scenario."""
        self.run_yaml_scenario("test_data_school_talent_development_competition.yaml")

    def test_action_view_competitions(self):
        """Check the action opened by the Competitions smart button.

        Pure Python on purpose: ``action_view_competitions`` returns an
        ``ir.actions.act_window`` dict, and ``action: call`` of
        ``odoo-yaml-test`` discards the return value of a method.
        Trigger ``P1``, limitation ``L-01``.
        """
        env = self.env
        grade_type = env["school_grade_type"].create(
            {"name": "SSTDC Grade Type", "code": "SSTDCGT"}
        )
        school = env["school"].create(
            {"name": "SSTDC School", "code": "SSTDCSC", "grade_type_id": grade_type.id}
        )
        year = env["school_academic_year"].create(
            {
                "name": "SSTDC Year",
                "code": "SSTDCAY",
                "date_start": "2026-07-01",
                "date_end": "2027-06-30",
            }
        )
        contact = env["res.partner"].create({"name": "SSTDC Student Contact"})
        student = env["school_student"].create(
            {
                "name": "SSTDC Student",
                "code": "SSTDCST",
                "contact_id": contact.id,
                "school_id": school.id,
            }
        )
        coach = env["res.partner"].create({"name": "SSTDC Coach"})
        program = env["school_talent_program"].create(
            {
                "name": "SSTDC Program",
                "code": "SSTDCPR",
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
            }
        )
        env["school_talent_development_coach"].create(
            {"development_id": development.id, "coach_partner_id": coach.id}
        )
        env["school_talent_development_participant"].create(
            {"development_id": development.id, "student_id": student.id}
        )
        admin = env.ref("base.user_admin")
        development.invalidate_cache()
        development.with_user(admin).action_confirm()
        development.invalidate_cache()
        development.with_user(admin).action_approve_approval()
        level = env["school_competition_level"].create(
            {"name": "SSTDC Level", "code": "SSTDCLV"}
        )
        competition = env["school_competition"].create(
            {
                "school_id": school.id,
                "talent_type": "academic",
                "level_id": level.id,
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
        action = development.action_view_competitions()
        self.assertEqual(action["type"], "ir.actions.act_window")
        self.assertEqual(action["res_model"], "school_competition")
        self.assertIn(
            ("id", "in", [competition.id]), [tuple(d) for d in action["domain"]]
        )
