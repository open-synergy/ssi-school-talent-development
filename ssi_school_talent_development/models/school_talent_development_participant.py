# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class SchoolTalentDevelopmentParticipant(models.Model):
    """Represents one student who takes part in a talent development.

    The homeroom of the student is taken from the active enrollment when
    the student is selected and is frozen from then on, so a later
    change of homeroom does not change the participant. A student can
    take part once in the same talent development. The participants can
    only be changed while the document is in draft.
    """

    _name = "school_talent_development_participant"
    _description = "School Talent Development Participant"
    _order = "development_id, id"

    development_id = fields.Many2one(
        string="Talent Development",
        comodel_name="school_talent_development",
        required=True,
        ondelete="cascade",
        help="Talent development this participant belongs to.",
    )
    student_id = fields.Many2one(
        string="Student",
        comodel_name="school_student",
        required=True,
        ondelete="restrict",
        help="Student who takes part in the talent development.",
    )
    homeroom_id = fields.Many2one(
        string="Homeroom",
        comodel_name="school_homeroom",
        compute="_compute_homeroom_id",
        store=True,
        readonly=False,
        compute_sudo=True,
        help="Homeroom of the student when the student was selected. It "
        "is taken from the active enrollment and is not updated when "
        "the student moves to another homeroom.",
    )
    notes = fields.Text(
        string="Notes",
        help="Free-form notes about the participant.",
    )

    @api.depends("student_id")
    def _compute_homeroom_id(self):
        """Take the homeroom from the active enrollment of the student.

        It depends on the student only, so the homeroom is frozen when
        the student is selected and a later move of the student does not
        change it.
        """
        for record in self:
            result = record.student_id.active_enrollment_id.homeroom_id
            record.homeroom_id = result

    @api.constrains("development_id", "student_id")
    def _check_unique_student(self):
        """Check that a student takes part once in a talent development.

        :raises ValidationError: when the student already takes part in
            the same talent development.
        """
        for record in self:
            domain = [
                ("id", "!=", record.id),
                ("development_id", "=", record.development_id.id),
                ("student_id", "=", record.student_id.id),
            ]
            if self.search_count(domain):
                error_message = (
                    _(
                        """
Context: Save talent development participant
Database ID: %s
Problem: This student already takes part in the talent development
Solution: Remove the duplicate participant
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
Context: Change talent development participant
Problem: The participants can only be changed while the talent development is in draft
Solution: Restart the talent development to draft first
"""
            )
            raise UserError(error_message)

    @api.model_create_multi
    def create(self, vals_list):
        """Create the participants, only while the document is in draft.

        :param list vals_list: values of the new participants.
        :return: the created participants
        :raises UserError: when a talent development is not in draft.
        """
        developments = self.env["school_talent_development"].browse(
            [v["development_id"] for v in vals_list if v.get("development_id")]
        )
        self._check_development_draft(developments)
        return super().create(vals_list)

    def write(self, vals):
        """Write the participants, only while the document is in draft.

        :param dict vals: values to write.
        :return: True
        :raises UserError: when a talent development is not in draft.
        """
        self._check_development_draft(self.mapped("development_id"))
        return super().write(vals)

    def unlink(self):
        """Delete the participants, only while the document is in draft.

        :return: True
        :raises UserError: when a talent development is not in draft.
        """
        self._check_development_draft(self.mapped("development_id"))
        return super().unlink()
