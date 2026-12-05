# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

from odoo.addons.ssi_decorator import ssi_decorator


class SchoolTalentDevelopmentSession(models.Model):
    """Represents one training session of a talent development.

    A session is a document of one meeting of the coaching: its date,
    time, topic, the coaches who ran it and the attendance of the
    participants. It is made in draft, finished or cancelled and has no
    approval. It can only be made while its talent development is open
    and it can only be finished while the talent development is still
    open. The coaches and the attendance of a session can only be
    changed while the session is in draft, so finishing the session
    locks them.
    """

    _name = "school_talent_development_session"
    _inherit = [
        "mixin.transaction_cancel",
        "mixin.transaction_done",
    ]
    _description = "School Talent Development Session"
    _order = "date desc, id desc"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True

    # Attributes related to add element on form view automatically
    _statusbar_visible_label = "draft,done"
    _policy_field_order = [
        "done_ok",
        "cancel_ok",
        "restart_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_done",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_done",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "done"

    development_id = fields.Many2one(
        string="Talent Development",
        comodel_name="school_talent_development",
        required=True,
        ondelete="cascade",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Talent development the session belongs to. A session can "
        "only be made while the talent development is open.",
    )
    date = fields.Date(
        string="Date",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Day the session is held. It must be between the first and "
        "the last day of the talent development.",
    )
    time_start = fields.Float(
        string="Time Start",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Hour the session starts.",
    )
    time_end = fields.Float(
        string="Time End",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Hour the session ends. It must be after the hour the " "session starts.",
    )
    topic = fields.Char(
        string="Topic",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Topic that is trained in the session.",
    )
    location = fields.Char(
        string="Location",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Place where the session is held.",
    )
    description = fields.Text(
        string="Description",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Free-form description of the session.",
    )
    coach_ids = fields.One2many(
        string="Coaches",
        comodel_name="school_talent_development_session_coach",
        inverse_name="session_id",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Coaches who ran the session. They can only be changed "
        "while the session is in draft.",
    )
    attendance_ids = fields.One2many(
        string="Attendances",
        comodel_name="school_talent_development_session_attendance",
        inverse_name="session_id",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Attendance of the participants. It can only be changed "
        "while the session is in draft.",
    )

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch

    @api.model
    def _get_policy_field(self):
        res = super(SchoolTalentDevelopmentSession, self)._get_policy_field()
        policy_field = [
            "done_ok",
            "cancel_ok",
            "restart_ok",
            "manual_number_ok",
        ]
        res += policy_field
        return res

    @ssi_decorator.pre_done_check()
    def _01_check_development_open(self):
        """Check that the talent development of the session is open.

        :raises UserError: when the talent development is not open.
        """
        self.ensure_one()
        if self.development_id.state != "open":
            error_message = (
                _(
                    """
Context: Finish talent development session
Database ID: %s
Problem: The talent development of the session is not open
Solution: A session can only be finished while its talent development is open
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    def action_load_participants(self):
        """Make an attendance line for each participant without one.

        Triggered by the **Load Participants** button. A participant who
        already has an attendance line is skipped, so calling it again
        does not duplicate the lines. The new lines are present.
        """
        attendance_model = self.env["school_talent_development_session_attendance"]
        for record in self:
            existing = record.attendance_ids.mapped("participant_id")
            for participant in record.development_id.participant_ids - existing:
                attendance_model.create(
                    {
                        "session_id": record.id,
                        "participant_id": participant.id,
                        "attendance_state": "present",
                    }
                )

    @api.constrains("development_id")
    def _check_development_open(self):
        """Check that the talent development is open.

        :raises ValidationError: when the talent development of the
            session is not open.
        """
        for record in self:
            if record.development_id.state != "open":
                error_message = (
                    _(
                        """
Context: Save talent development session
Database ID: %s
Problem: The talent development of the session is not open
Solution: Open the talent development before making a session
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    @api.constrains("date", "development_id")
    def _check_date_range(self):
        """Check that the date is within the talent development dates.

        :raises ValidationError: when the date is before the first day or
            after the last day of the talent development.
        """
        for record in self:
            development = record.development_id
            if record.date and development.date_start and development.date_end:
                if not development.date_start <= record.date <= development.date_end:
                    error_message = (
                        _(
                            """
Context: Save talent development session
Database ID: %s
Problem: The date is outside the dates of the talent development
Solution: Select a date between the first and the last day of the talent development
"""
                        )
                        % (record.id,)
                    )
                    raise ValidationError(error_message)

    @api.constrains("time_start", "time_end")
    def _check_time_range(self):
        """Check that the session ends after it starts.

        The check only applies when the time end is filled.

        :raises ValidationError: when ``time_end`` is not after
            ``time_start``.
        """
        for record in self:
            if record.time_end and record.time_end <= record.time_start:
                error_message = (
                    _(
                        """
Context: Save talent development session
Database ID: %s
Problem: The time end is not after the time start
Solution: Change the time end so it is after the time start
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
