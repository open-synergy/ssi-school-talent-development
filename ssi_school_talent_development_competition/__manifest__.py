# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "School Talent Development + Competition",
    "version": "14.0.1.0.4",
    "website": "https://simetri-sinergi.id",
    "author": "PT. Simetri Sinergi Indonesia, OpenSynergy Indonesia, "
    "Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "auto_install": True,
    "depends": [
        "ssi_school_talent_development",
        "ssi_school_competition",
        "web_tour",
    ],
    "data": [
        "views/school_competition.xml",
        "views/school_talent_development.xml",
        "views/assets.xml",
    ],
}
