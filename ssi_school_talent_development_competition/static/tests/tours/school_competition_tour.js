// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define(
    "ssi_school_talent_development_competition.school_competition_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // IK: docs/school_competition/01-create.md
        // Delta-only tour (E1): asserts the Talent Development column
        // this module adds to the participant lines of the create form.
        // It does not fill in or save the required fields of the base
        // module -- the create tour of ssi_school_competition covers that.
        tour.register(
            "ssi_school_talent_development_competition_competition_create",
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
                    content: "Open the Student Activities menu",
                    trigger:
                        ".o_menu_sections " +
                        '[data-menu-xmlid="ssi_school.menu_school_student_activity"]',
                },
                {
                    content: "Open the Competitions menu",
                    trigger:
                        ".o_menu_sections " +
                        '[data-menu-xmlid="ssi_school_competition.school_competition_menu"]',
                },
                {
                    // Gate on the destination action, not on any list view.
                    content: "Competitions list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Competitions)",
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
                    content: "Open the Participants tab",
                    trigger: ".o_notebook .nav-link:contains(Participants)",
                },
                {
                    content: "Add a participant line",
                    trigger: ".o_field_x2many_list_row_add a",
                    extra_trigger: ".o_form_view.o_form_editable",
                },
                {
                    content: "Talent Development field is present on the line",
                    trigger:
                        ".o_selected_row .o_field_many2one[name='talent_development_id']",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ]
        );
    }
);
