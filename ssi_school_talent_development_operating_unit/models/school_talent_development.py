# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class SchoolTalentDevelopment(models.Model):
    # Adds ``operating_unit_id`` (via ``mixin.single_operating_unit``) so
    # a talent development can be scoped to one operating unit. The field
    # defaults to the current user's default Operating Unit and can only
    # be changed while the document is a draft. Visibility is narrowed by
    # this module's record rule. The training sessions of the document
    # take their Operating Unit from it (see the session extension), so
    # no propagation code is needed here.
    _name = "school_talent_development"
    _inherit = [
        "school_talent_development",
        "mixin.single_operating_unit",
    ]

    operating_unit_id = fields.Many2one(
        readonly=True,
        states={
            "draft": [
                ("readonly", False),
            ],
        },
        help="Operating unit that owns this talent development. It "
        "defaults to the default operating unit of the user and can "
        "only be changed while the document is a draft. Its training "
        "sessions follow it.",
    )
