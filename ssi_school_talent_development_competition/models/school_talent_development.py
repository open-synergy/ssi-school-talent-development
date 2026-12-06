# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models


class SchoolTalentDevelopment(models.Model):
    # Shows the competitions joined by the participants of a talent
    # development, as a read-only list, a counter and a smart button.
    _inherit = "school_talent_development"

    competition_participant_ids = fields.One2many(
        string="Competition Participants",
        comodel_name="school_competition_participant",
        inverse_name="talent_development_id",
        readonly=True,
        help="Participant lines of competitions that name this talent "
        "development. They are set on the competition, not here.",
    )
    competition_count = fields.Integer(
        string="Competition Count",
        compute="_compute_competition_count",
        compute_sudo=True,
        help="Number of different competitions that name this talent " "development.",
    )

    @api.depends("competition_participant_ids.competition_id")
    def _compute_competition_count(self):
        """Count the different competitions of the participant lines."""
        for record in self:
            competitions = record.competition_participant_ids.mapped("competition_id")
            result = len(competitions)
            record.competition_count = result

    def action_view_competitions(self):
        """Open the competitions joined by the participants.

        :return: ``ir.actions.act_window`` listing the competitions that
            name this talent development, in tree and form view.
        :raises ValueError: ``self`` is not a single record.
        """
        self.ensure_one()
        competitions = self.competition_participant_ids.mapped("competition_id")
        return {
            "type": "ir.actions.act_window",
            "name": _("Competitions"),
            "res_model": "school_competition",
            "view_mode": "tree,form",
            "domain": [("id", "in", competitions.ids)],
        }
