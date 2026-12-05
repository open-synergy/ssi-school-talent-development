# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError


class SchoolTalentDevelopmentSessionAttendance(models.Model):
    """Represents the attendance of one participant at one session.

    There is one line for each participant of the talent development of
    the session. The attendance of a session can only be changed while
    the session is in draft, so finishing the session locks it.
    """

    _name = "school_talent_development_session_attendance"
    _description = "School Talent Development Session Attendance"
    _order = "session_id, id"

    session_id = fields.Many2one(
        string="Session",
        comodel_name="school_talent_development_session",
        required=True,
        ondelete="cascade",
        help="Training session this attendance line belongs to.",
    )
    participant_id = fields.Many2one(
        string="Participant",
        comodel_name="school_talent_development_participant",
        required=True,
        ondelete="restrict",
        help="Participant of the talent development of the session.",
    )
    student_id = fields.Many2one(
        string="Student",
        comodel_name="school_student",
        related="participant_id.student_id",
        store=True,
        compute_sudo=True,
        help="Student of the participant.",
    )
    attendance_state = fields.Selection(
        string="Attendance",
        selection=[
            ("present", "Present"),
            ("absent", "Absent"),
            ("excused", "Excused"),
            ("late", "Late"),
        ],
        required=True,
        default="present",
        help="Whether the participant was present at the session.",
    )
    note = fields.Text(
        string="Note",
        help="Free-form note about the attendance of the participant.",
    )

    @api.constrains("session_id", "participant_id")
    def _check_participant(self):
        """Check the participant of the attendance line.

        The participant must take part in the talent development of the
        session and can only have one attendance line in the session.

        :raises ValidationError: when the participant belongs to another
            talent development or already has a line in the session.
        """
        for record in self:
            session = record.session_id
            participant = record.participant_id
            if participant.development_id != session.development_id:
                error_message = (
                    _(
                        """
Context: Save session attendance
Database ID: %s
Problem: The participant does not take part in the talent development of the session
Solution: Select a participant of the talent development of the session
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
            domain = [
                ("id", "!=", record.id),
                ("session_id", "=", session.id),
                ("participant_id", "=", participant.id),
            ]
            if self.search_count(domain):
                error_message = (
                    _(
                        """
Context: Save session attendance
Database ID: %s
Problem: This participant already has an attendance line in the session
Solution: Remove the duplicate attendance line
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
Context: Change session attendance
Problem: The attendance of a session can only be changed while the session is in draft
Solution: Restart the session to draft first
"""
            )
            raise UserError(error_message)

    @api.model_create_multi
    def create(self, vals_list):
        """Create the attendance lines, only while the session is draft.

        :param list vals_list: values of the new attendance lines.
        :return: the created attendance lines
        :raises UserError: when a session is not in draft.
        """
        sessions = self.env["school_talent_development_session"].browse(
            [v["session_id"] for v in vals_list if v.get("session_id")]
        )
        self._check_session_draft(sessions)
        return super().create(vals_list)

    def write(self, vals):
        """Write the attendance lines, only while the session is draft.

        :param dict vals: values to write.
        :return: True
        :raises UserError: when a session is not in draft.
        """
        self._check_session_draft(self.mapped("session_id"))
        return super().write(vals)

    def unlink(self):
        """Delete the attendance lines, only while the session is draft.

        :return: True
        :raises UserError: when a session is not in draft.
        """
        self._check_session_draft(self.mapped("session_id"))
        return super().unlink()
