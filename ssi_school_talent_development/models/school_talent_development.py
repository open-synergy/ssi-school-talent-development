# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

from odoo.addons.ssi_decorator import ssi_decorator


class SchoolTalentDevelopment(models.Model):
    """Represents the execution of a talent program in one academic year.

    A talent development is a transaction document of one talent
    program and one academic year, optionally limited to one academic
    term. It lists the coaches, who are school teachers or external
    persons, the participating students and the training sessions. It
    is made in draft, confirmed, approved and thereby opened, and then
    finished or terminated. The coaches and the participants can only
    be changed while the document is in draft, and a training session
    can only be made while the document is open.
    """

    _name = "school_talent_development"
    _inherit = [
        "mixin.transaction_terminate",
        "mixin.transaction_cancel",
        "mixin.transaction_done",
        "mixin.transaction_open",
        "mixin.transaction_confirm",
    ]
    _description = "School Talent Development"
    _order = "academic_year_id, program_id, id"

    # Multiple approval attribute
    _approval_from_state = "draft"
    _approval_to_state = "open"
    _approval_state = "confirm"
    _after_approved_method = "action_open"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True
    _automatically_insert_open_button = False
    _automatically_insert_open_policy_fields = False
    _automatically_insert_multiple_approval_page = True

    # Attributes related to add element on form view automatically
    _statusbar_visible_label = "draft,confirm,open,done"
    _policy_field_order = [
        "confirm_ok",
        "approve_ok",
        "reject_ok",
        "restart_approval_ok",
        "done_ok",
        "terminate_ok",
        "cancel_ok",
        "restart_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "action_done",
        "%(ssi_transaction_terminate_mixin.base_select_terminate_reason_action)d",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_reject",
        "dom_open",
        "dom_done",
        "dom_terminate",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "open"

    # Redeclare the state selection so that the translation entries of
    # the state values belong to this module. The values and labels are
    # identical with the mixins, only the module is recorded.
    state = fields.Selection(
        selection_add=[
            ("draft", "Draft"),
            ("confirm", "Waiting for Approval"),
            ("reject", "Rejected"),
            ("open", "On Progress"),
            ("done", "Done"),
            ("terminate", "Terminated"),
            ("cancel", "Cancelled"),
        ],
        ondelete={
            "confirm": "set default",
            "reject": "set default",
            "open": "set default",
            "done": "set default",
            "terminate": "set default",
            "cancel": "set default",
        },
    )

    company_id = fields.Many2one(
        string="Company",
        comodel_name="res.company",
        required=True,
        default=lambda self: self.env.company,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Company the talent development belongs to.",
    )
    program_id = fields.Many2one(
        string="Program",
        comodel_name="school_talent_program",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Talent program that is executed by this document.",
    )
    school_id = fields.Many2one(
        string="School",
        comodel_name="school",
        related="program_id.school_id",
        store=True,
        compute_sudo=True,
        help="School of the program, taken from the program.",
    )
    talent_type = fields.Selection(
        string="Talent Type",
        related="program_id.talent_type",
        store=True,
        compute_sudo=True,
        help="Whether the program is academic or non-academic, taken "
        "from the program.",
    )
    academic_year_id = fields.Many2one(
        string="Academic Year",
        comodel_name="school_academic_year",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Academic year the talent development is executed in.",
    )
    academic_term_id = fields.Many2one(
        string="Academic Term",
        comodel_name="school_academic_term",
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Optional academic term the talent development is limited "
        "to. When it is filled, it must belong to the academic year.",
    )
    date_start = fields.Date(
        string="Date Start",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="First day of the talent development.",
    )
    date_end = fields.Date(
        string="Date End",
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Last day of the talent development. It cannot be before "
        "the first day.",
    )
    coach_ids = fields.One2many(
        string="Coaches",
        comodel_name="school_talent_development_coach",
        inverse_name="development_id",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Coaches of the talent development, school teachers or "
        "external persons. They can only be changed while the document "
        "is in draft.",
    )
    participant_ids = fields.One2many(
        string="Participants",
        comodel_name="school_talent_development_participant",
        inverse_name="development_id",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Students who take part in the talent development. They "
        "can only be changed while the document is in draft.",
    )
    session_ids = fields.One2many(
        string="Training Sessions",
        comodel_name="school_talent_development_session",
        inverse_name="development_id",
        readonly=True,
        groups="ssi_school_talent_development."
        "school_talent_development_session_viewer_group",
        help="Training sessions held for the talent development.",
    )

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch

    @api.model
    def _get_policy_field(self):
        res = super(SchoolTalentDevelopment, self)._get_policy_field()
        policy_field = [
            "confirm_ok",
            "approve_ok",
            "reject_ok",
            "restart_approval_ok",
            "open_ok",
            "done_ok",
            "terminate_ok",
            "cancel_ok",
            "restart_ok",
            "manual_number_ok",
        ]
        res += policy_field
        return res

    @ssi_decorator.pre_confirm_check()
    def _01_check_coach_and_participant(self):
        """Check that the document has a coach and a participant.

        :raises UserError: when the document has no coach or no
            participant.
        """
        self.ensure_one()
        if not self.coach_ids or not self.participant_ids:
            error_message = (
                _(
                    """
Context: Confirm talent development
Database ID: %s
Problem: The talent development needs at least one coach and one participant
Solution: Add a coach and a participant before confirming
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    @api.onchange("program_id")
    def onchange_coach_ids(self):
        """Offer the default coaches of the program as the coaches.

        One coach line is made for each default coach of the program,
        but only while the coaches are still empty, so coaches that
        were already entered are never replaced.
        """
        if not self.program_id or self.coach_ids:
            return
        self.coach_ids = [
            (0, 0, {"teacher_id": teacher.id})
            for teacher in self.program_id.default_teacher_ids
        ]

    @api.constrains("date_start", "date_end")
    def _check_date_range(self):
        """Check that the last day is not before the first day.

        :raises ValidationError: when ``date_end`` is before
            ``date_start``.
        """
        for record in self:
            if record.date_start and record.date_end:
                if record.date_end < record.date_start:
                    error_message = (
                        _(
                            """
Context: Save talent development
Database ID: %s
Problem: The date end is before the date start
Solution: Change the date end so it is not before the date start
"""
                        )
                        % (record.id,)
                    )
                    raise ValidationError(error_message)

    @api.constrains("academic_year_id", "academic_term_id")
    def _check_academic_term_year(self):
        """Check that the academic term belongs to the academic year.

        :raises ValidationError: when the academic term is filled with a
            term of another academic year.
        """
        for record in self:
            term = record.academic_term_id
            if term and term.year_id != record.academic_year_id:
                error_message = (
                    _(
                        """
Context: Save talent development
Database ID: %s
Problem: The academic term does not belong to the academic year
Solution: Select a term of the academic year or leave the term empty
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)
