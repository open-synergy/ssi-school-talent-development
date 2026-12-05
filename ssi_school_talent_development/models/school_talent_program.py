# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class SchoolTalentProgram(models.Model):  # pylint: disable=too-few-public-methods
    """Represents one talent development program of a school.

    A program is the master record of a field of achievement coaching,
    for example a mathematics olympiad or badminton. It is either
    academic or non-academic and may carry the teachers that usually
    coach it. The yearly execution of the program is recorded in the
    talent development document, which refers to the program.
    """

    _name = "school_talent_program"
    _inherit = ["mixin.master_data"]
    _description = "School Talent Program"

    school_id = fields.Many2one(
        string="School",
        comodel_name="school",
        required=True,
        ondelete="restrict",
        help="The school that runs this talent development program.",
    )
    talent_type = fields.Selection(
        string="Talent Type",
        selection=[
            ("academic", "Academic"),
            ("non_academic", "Non-Academic"),
        ],
        required=True,
        help="Whether the program develops an academic or a non-academic "
        "talent of the students.",
    )
    field_area = fields.Char(
        string="Field",
        required=True,
        help="Field of achievement the program coaches, for example a "
        "mathematics olympiad or badminton.",
    )
    default_teacher_ids = fields.Many2many(
        string="Default Coaches",
        comodel_name="school_teacher",
        relation="rel_school_talent_program_2_teacher",
        column1="program_id",
        column2="teacher_id",
        help="Teachers who usually coach this program. They are offered "
        "as the coaches of a new talent development of the program.",
    )
    description = fields.Text(
        string="Description",
        help="Free-form description of the program.",
    )
