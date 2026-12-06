// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define(
    "ssi_school_talent_development_competition.school_talent_development_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // IK: docs/school_talent_development/12-view-competitions.md
        tour.register(
            "ssi_school_talent_development_competition_development_view_competitions",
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
                    content: "Open the Talent Developments menu",
                    trigger:
                        ".o_menu_sections " +
                        '[data-menu-xmlid="ssi_school_talent_development.school_talent_development_menu"]',
                },
                {
                    // Gate on the destination action, not on any list view.
                    content: "Talent Developments list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Talent Developments)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "Open the talent development",
                    trigger:
                        ".o_data_row:contains(TOUR STDC Development) .o_data_cell:first",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Competitions smart button is displayed",
                    trigger:
                        ".o_form_view.o_form_readonly .oe_stat_button[name='action_view_competitions']",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "Click the Competitions smart button",
                    trigger:
                        ".o_form_view.o_form_readonly .oe_stat_button[name='action_view_competitions']",
                },
                {
                    // Gate on the destination action, not on the old form.
                    content: "Competitions list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Competitions)",
                    extra_trigger: ".o_list_view",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "The competition of the participant is listed",
                    trigger: ".o_data_row:contains(TOUR STDC Level)",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ]
        );
    }
);
