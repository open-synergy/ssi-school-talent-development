# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolTalentDevelopmentSession(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover the training session of a talent development.

    The scenarios cover the creation, the participants loading, the
    attendance lock, the constraints and the workflow of the session.
    """

    def test_school_talent_development_session(self):
        """Run the talent development session scenarios."""
        self.run_yaml_scenario("test_data_school_talent_development_session.yaml")
