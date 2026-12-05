# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolTalentProgram(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover the master data of the talent program."""

    def test_school_talent_program(self):
        """Run the talent program scenarios."""
        self.run_yaml_scenario("test_data_school_talent_program.yaml")
