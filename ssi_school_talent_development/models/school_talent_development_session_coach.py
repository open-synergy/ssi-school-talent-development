# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class SchoolTalentDevelopmentSessionCoach(models.Model):
    """Represents one coach who ran a training session.

    A coach of a session is either a school teacher or an external
    person, never both. The coaches of a session can only be changed
    while the session is in draft.
    """

    _name = "school_talent_development_session_coach"
    _description = "School Talent Development Session Coach"
    _order = "session_id, id"

    session_id = fields.Many2one(
        string="Session",
        comodel_name="school_talent_development_session",
        required=True,
        ondelete="cascade",
        help="Training session this coach belongs to.",
    )
    teacher_id = fields.Many2one(
        string="Teacher",
        comodel_name="school_teacher",
        ondelete="restrict",
        help="School teacher who ran the session. Exactly one of the "
        "teacher or the contact must be filled.",
    )
    partner_id = fields.Many2one(
        string="Contact",
        comodel_name="res.partner",
        ondelete="restrict",
        help="Person or institution, not a school teacher, who ran the "
        "session. Exactly one of the teacher or the contact must be "
        "filled.",
    )

    @api.constrains("session_id", "teacher_id", "partner_id")
    def _check_one_coach(self):
        """Check that exactly one of the teacher and the contact is set.

        :raises ValidationError: when both or none of the fields are
            filled.
        """
        for record in self:
            if bool(record.teacher_id) == bool(record.partner_id):
                error_message = (
                    _(
                        """
Context: Save session coach
Database ID: %s
Problem: Exactly one of the teacher and the contact must be filled
Solution: Fill either the teacher or the contact, not both
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_session_draft(self, sessions):
        """Check that the given sessions are in draft.

        :param sessions: ``school_talent_development_session`` records.
        :raises UserError: when one of them is not in draft.
        """
        if sessions.filtered(lambda r: r.state != "draft"):
            error_message = _(
                """
Context: Change session coach
Problem: The coaches of a session can only be changed while the session is in draft
Solution: Restart the session to draft first
"""
            )
            raise UserError(error_message)

    @api.model_create_multi
    def create(self, vals_list):
        """Create the coaches, only while the session is in draft.

        :param list vals_list: values of the new coaches.
        :return: the created coaches
        :raises UserError: when a session is not in draft.
        """
        sessions = self.env["school_talent_development_session"].browse(
            [v["session_id"] for v in vals_list if v.get("session_id")]
        )
        self._check_session_draft(sessions)
        return super().create(vals_list)

    def write(self, vals):
        """Write the coaches, only while the session is in draft.

        :param dict vals: values to write.
        :return: True
        :raises UserError: when a session is not in draft.
        """
        self._check_session_draft(self.mapped("session_id"))
        return super().write(vals)

    def unlink(self):
        """Delete the coaches, only while the session is in draft.

        :return: True
        :raises UserError: when a session is not in draft.
        """
        self._check_session_draft(self.mapped("session_id"))
        return super().unlink()
