# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolTalentDevelopmentOperatingUnit(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover Operating Unit handling on the talent development documents.

    Includes the Operating Unit of a new talent development, the
    Operating Unit that its sessions take from it, the read-only
    Operating Unit once the document is open, and record rule
    visibility.
    """

    def test_school_talent_development_operating_unit(self):
        """Run every Operating Unit scenario for the talent models."""
        self.run_yaml_scenario(
            "test_data_school_talent_development_operating_unit.yaml"
        )
