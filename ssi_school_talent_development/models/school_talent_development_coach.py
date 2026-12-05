# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class SchoolTalentDevelopmentCoach(models.Model):
    """Represents one coach of a talent development.

    A coach is either a school teacher or an external person such as a
    trainer or an institution, never both. The lines of a talent
    development can only be changed while the document is in draft.
    """

    _name = "school_talent_development_coach"
    _description = "School Talent Development Coach"
    _order = "development_id, id"

    development_id = fields.Many2one(
        string="Talent Development",
        comodel_name="school_talent_development",
        required=True,
        ondelete="cascade",
        help="Talent development this coach belongs to.",
    )
    teacher_id = fields.Many2one(
        string="Teacher",
        comodel_name="school_teacher",
        ondelete="restrict",
        help="School teacher who coaches. Exactly one of the teacher or "
        "the external coach must be filled.",
    )
    coach_partner_id = fields.Many2one(
        string="External Coach",
        comodel_name="res.partner",
        ondelete="restrict",
        help="Person or institution, not a school employee, who "
        "coaches. Exactly one of the teacher or the external coach "
        "must be filled.",
    )
    role = fields.Char(
        string="Role",
        default="Coach",
        help="Role of the coach in the talent development.",
    )

    @api.constrains("development_id", "teacher_id", "coach_partner_id")
    def _check_one_coach(self):
        """Check that exactly one of the teacher and the partner is set.

        :raises ValidationError: when both or none of the fields are
            filled.
        """
        for record in self:
            if bool(record.teacher_id) == bool(record.coach_partner_id):
                error_message = (
                    _(
                        """
Context: Save talent development coach
Database ID: %s
Problem: Exactly one of the teacher and the external coach must be filled
Solution: Fill either the teacher or the external coach, not both
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_development_draft(self, developments):
        """Check that the given talent developments are in draft.

        :param developments: ``school_talent_development`` records.
        :raises UserError: when one of them is not in draft.
        """
        if developments.filtered(lambda r: r.state != "draft"):
            error_message = _(
                """
Context: Change talent development coach
Problem: The coaches can only be changed while the talent development is in draft
Solution: Restart the talent development to draft first
"""
            )
            raise UserError(error_message)

    @api.model_create_multi
    def create(self, vals_list):
        """Create the coaches, only while the document is in draft.

        :param list vals_list: values of the new coaches.
        :return: the created coaches
        :raises UserError: when a talent development is not in draft.
        """
        developments = self.env["school_talent_development"].browse(
            [v["development_id"] for v in vals_list if v.get("development_id")]
        )
        self._check_development_draft(developments)
        return super().create(vals_list)

    def write(self, vals):
        """Write the coaches, only while the document is in draft.

        :param dict vals: values to write.
        :return: True
        :raises UserError: when a talent development is not in draft.
        """
        self._check_development_draft(self.mapped("development_id"))
        return super().write(vals)

    def unlink(self):
        """Delete the coaches, only while the document is in draft.

        :return: True
        :raises UserError: when a talent development is not in draft.
        """
        self._check_development_draft(self.mapped("development_id"))
        return super().unlink()
