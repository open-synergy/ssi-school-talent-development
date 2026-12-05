# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class SchoolTalentDevelopmentSession(models.Model):
    # The session is a child record of its talent development, so it
    # does not carry an Operating Unit of its own: ``operating_unit_id``
    # is a stored related field that follows the talent development,
    # and it is never propagated by hand. When the Operating Unit of the
    # talent development changes, every session follows it. Visibility
    # is narrowed by this module's record rule.
    _name = "school_talent_development_session"
    _inherit = [
        "school_talent_development_session",
    ]

    operating_unit_id = fields.Many2one(
        string="Operating Unit",
        comodel_name="operating.unit",
        related="development_id.operating_unit_id",
        store=True,
        index=True,
        help="Operating unit of the talent development of this session. "
        "It cannot be changed here.",
    )
