# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0, HttpCase does not set up
# cls.env in setUpClass, so fixtures written there would fail with
# AttributeError before the browser even starts.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolTalentProgram(HttpSavepointCase):
    """Tour tests for the ``school_talent_program`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the school, teacher and programs required by the tours.

        The edit and delete tours each get a program of their own.
        """
        super().setUpClass()
        env = cls.env
        # The tour user must be in the School Talent Program group.
        cls.admin = env.ref("base.user_admin")
        group = env.ref("ssi_school_talent_development.school_talent_program_group")
        cls.admin.write({"groups_id": [(4, group.id)]})
        grade_type = env["school_grade_type"].create(
            {"name": "TOUR Program Grade Type", "code": "/"}
        )
        cls.school = env["school"].create(
            {
                "name": "TOUR Program School",
                "code": "/",
                "grade_type_id": grade_type.id,
            }
        )
        partner = env["res.partner"].create({"name": "TOUR Program Coach Home"})
        employee = env["hr.employee"].create(
            {
                "name": "TOUR Program Coach Employee",
                "address_home_id": partner.id,
            }
        )
        cls.teacher = env["school_teacher"].create(
            {
                "name": "TOUR Program Coach",
                "code": "/",
                "employee_id": employee.id,
            }
        )
        values = {
            "code": "/",
            "school_id": cls.school.id,
            "talent_type": "academic",
        }
        cls.program_edit = env["school_talent_program"].create(
            dict(values, name="TOUR Program Edit", field_area="TOUR Edit Field")
        )
        cls.program_delete = env["school_talent_program"].create(
            dict(values, name="TOUR Program Delete", field_area="TOUR Del Field")
        )

    def test_create(self):
        """Run the create tour for ``school_talent_program``.

        IK: docs/school_talent_program/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_program_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour for ``school_talent_program``.

        IK: docs/school_talent_program/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_program_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour for ``school_talent_program``.

        IK: docs/school_talent_program/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_school_talent_development_school_talent_program_delete",
            login="admin",
        )
