// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define(
    "ssi_school_talent_development_operating_unit.school_talent_development_session_ou_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // IK: docs/school_talent_development_session/01-create.md
        // Delta-only tour (E1): asserts the Operating Unit field added by
        // this module is present on the create form (read-only, it follows the talent development). It does not fill
        // in or save the required fields of the base module -- the base
        // module's own create tour already covers that.
        tour.register(
            "ssi_school_talent_development_operating_unit_session_create",
            {
                test: true,
                url: "/web",
            },
            [
                tour.stepUtils.showAppsMenuItem(),
                {
                    content: "Open the School app",
                    trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
                },
                {
                    content: "Open the Talent Development menu",
                    trigger:
                        ".o_menu_sections " +
                        '[data-menu-xmlid="ssi_school_talent_development.menu_talent_development_root"]',
                },
                {
                    content: "Open the Training Sessions menu",
                    trigger:
                        ".o_menu_sections " +
                        '[data-menu-xmlid="ssi_school_talent_development.school_talent_development_session_menu"]',
                },
                {
                    content: "Training Sessions list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Training Sessions)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "Click Create",
                    trigger: ".o_list_button_add",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is open in edit mode",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "Operating Unit field is present on the create form",
                    trigger: ".o_field_widget[name='operating_unit_id']",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ]
        );
    }
);
