# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, models
from odoo.exceptions import ValidationError


class SchoolCompetition(models.Model):
    # Guards the school of the competition against the talent
    # development links of its participants. The participant side is
    # checked by its own constraint, which a change of the school of the
    # competition never triggers, so the rule is checked again here.
    _inherit = "school_competition"

    @api.constrains("school_id")
    def _check_talent_development_school_change(self):
        """Check the school of the competition against its participants.

        Runs on every create or write touching ``school_id``. The rule
        itself stays in the extension point
        ``_check_talent_development_school`` of the participant.

        :raises ValidationError: a participant is linked to a talent
            development that belongs to another school than the
            competition.
        """
        for competition in self.sudo():
            for participant in competition.participant_ids:
                if not participant.talent_development_id:
                    continue
                if participant._check_talent_development_school():
                    continue
                error_message = _(
                    "\n"
                    "Context: Change competition school\n"
                    "Database ID: %s\n"
                    "Problem: Talent development '%s' of participant '%s' "
                    "belongs to another school than the competition\n"
                    "Solution: Clear the talent development of the "
                    "participant, or keep the school of the competition\n"
                ) % (
                    competition.id,
                    participant.talent_development_id.display_name,
                    participant.student_id.name,
                )
                raise ValidationError(error_message)
