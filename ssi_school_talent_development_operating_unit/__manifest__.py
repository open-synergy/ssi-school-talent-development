# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "School Talent Development + Operating Unit",
    "version": "14.0.1.0.0",
    "website": "https://simetri-sinergi.id",
    "author": "PT. Simetri Sinergi Indonesia, OpenSynergy Indonesia, "
    "Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": [
        "ssi_school_talent_development",
        "ssi_operating_unit_mixin",
        "web_tour",
    ],
    "data": [
        "security/ir_module_category/school_talent_development_operating_unit.xml",
        "security/res_group/school_talent_development.xml",
        "security/ir_rule/school_talent_development.xml",
        "security/ir_rule/school_talent_development_session.xml",
        "views/school_talent_development.xml",
        "views/school_talent_development_session.xml",
        "views/assets.xml",
    ],
}
