# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class SchoolCompetitionParticipant(models.Model):
    # Adds an optional link from a competition participant to the talent
    # development the student trained in. A competition without any
    # talent development stays valid. The link is editable only while
    # the competition is in draft, because the participant lines of the
    # competition are read-only in every other state.
    _inherit = "school_competition_participant"

    talent_development_id = fields.Many2one(
        string="Talent Development",
        comodel_name="school_talent_development",
        ondelete="restrict",
        help="Talent development the student trained in before taking "
        "part in the competition. Optional. The student must be a "
        "participant of it and it must belong to the school of the "
        "competition.",
    )

    @api.constrains("competition_id", "talent_development_id", "student_id")
    def _check_talent_development(self):
        """Check the talent development of the participant.

        Runs on every create or write touching ``competition_id``,
        ``talent_development_id`` or ``student_id``. Nothing is checked
        while ``talent_development_id`` is empty.

        :raises ValidationError: the student is not a participant of
            the talent development, or the talent development belongs
            to another school than the competition.
        """
        for record in self.sudo():
            if not record.talent_development_id:
                continue
            if not record._check_talent_development_student():
                error_message = (
                    _(
                        """
Context: Set competition participant
Database ID: %s
Problem: Student '%s' is not a participant of talent development '%s'
Solution: Choose a talent development the student takes part in, or leave it empty
"""
                    )
                    % (
                        record.id,
                        record.student_id.name,
                        record.talent_development_id.display_name,
                    )
                )
                raise ValidationError(error_message)
            if not record._check_talent_development_school():
                error_message = (
                    _(
                        """
Context: Set competition participant
Database ID: %s
Problem: Talent development '%s' belongs to another school than the competition
Solution: Choose a talent development of the school of the competition
"""
                    )
                    % (record.id, record.talent_development_id.display_name)
                )
                raise ValidationError(error_message)

    def _check_talent_development_student(self):
        """Return whether the student takes part in the talent development.

        Extension point of the ``_check_talent_development`` constraint:
        override it to change the rule.

        :return: ``True`` when the student is a participant of the
            talent development.
        :raises ValueError: ``self`` is not a single record.
        """
        self.ensure_one()
        students = self.talent_development_id.participant_ids.mapped("student_id")
        return self.student_id in students

    def _check_talent_development_school(self):
        """Return whether the talent development fits the competition.

        Extension point of the ``_check_talent_development`` constraint:
        override it to change the rule.

        :return: ``True`` when the talent development belongs to the
            school of the competition.
        :raises ValueError: ``self`` is not a single record.
        """
        self.ensure_one()
        school = self.talent_development_id.school_id
        return school == self.competition_id.school_id
