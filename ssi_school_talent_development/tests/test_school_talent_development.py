# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolTalentDevelopment(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover the talent development document.

    The scenarios cover the onchange, the constraints and the workflow
    of the document and the lines of the coaches and the participants.
    """

    def test_school_talent_development(self):
        """Run the talent development scenarios."""
        self.run_yaml_scenario("test_data_school_talent_development.yaml")
