// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_school_talent_development.school_talent_program_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // Shared navigation block -- Flow 1 of every school_talent_program IK:
    // "Open the School > Talent Development (Configuration) > Talent
    // Programs menu." "Talent Development" is a level-3 grouping menuitem
    // without action=, so 14.0 renders it as a non-clickable dropdown
    // header and there is no step for it.
    function openProgramList() {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the School app",
                trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
            },
            {
                content: "Open the Configuration menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school.menu_school_configuration"]',
            },
            {
                content: "Open the Talent Programs menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school_talent_development.school_talent_program_menu"]',
            },
            {
                // Gate: wait for the TARGET action to be mounted.
                content: "Talent Programs list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Talent Programs)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];
    }

    // IK: docs/school_talent_program/01-create.md
    tour.register(
        "ssi_school_talent_development_school_talent_program_create",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // ── Flow 1 — Open the Talent Programs menu.
            openProgramList(),
            [
                // ── Flow 2 — Click the Create button.
                {
                    content: "Click Create",
                    trigger: ".o_list_button_add",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is open in edit mode",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only.
                    },
                },
                // ── Flow 3 — Fill in the required fields.
                {
                    content: "Fill in Name",
                    trigger: ".o_field_widget[name='name']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text TOUR Program Created",
                },
                {
                    content: "Fill in Code",
                    trigger: ".o_field_widget[name='code']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text /",
                },
                {
                    content: "Select the School",
                    trigger: ".o_field_many2one[name='school_id'] input",
                    run: "text TOUR Program School",
                },
                {
                    content: "Pick the School from the dropdown",
                    trigger:
                        ".ui-autocomplete .ui-menu-item a:contains(TOUR Program School)",
                    in_modal: false,
                },
                {
                    content: "Select the Talent Type",
                    trigger: "select.o_field_widget[name='talent_type']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text Academic",
                },
                {
                    content: "Fill in Field",
                    trigger: ".o_field_widget[name='field_area']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text TOUR Program Field",
                },
                {
                    content: "Select a Default Coach",
                    trigger: ".o_field_widget[name='default_teacher_ids'] input",
                    run: "text TOUR Program Coach",
                },
                {
                    content: "Pick the coach from the dropdown",
                    trigger:
                        ".ui-autocomplete .ui-menu-item a:contains(TOUR Program Coach)",
                    in_modal: false,
                },
                {
                    content: "Fill in Description",
                    trigger: ".o_field_widget[name='description']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text TOUR Program Description",
                },
                // ── Flow 4 — Click Save.
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },
                // ── Post-Condition — A new Talent Program record is created.
                {
                    content: "Record is saved and shows the new program",
                    trigger:
                        ".o_form_view.o_form_readonly .o_field_widget[name='name']:contains(TOUR Program Created)",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        )
    );

    // IK: docs/school_talent_program/02-edit.md
    tour.register(
        "ssi_school_talent_development_school_talent_program_edit",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // ── Flow 1 — Open the Talent Programs menu.
            openProgramList(),
            [
                // ── Flow 2 — Find and open the record to edit.
                {
                    content: "Open the record",
                    trigger:
                        ".o_data_row:contains(TOUR Program Edit) .o_data_cell:first",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is open",
                    trigger: ".o_form_view",
                    run: function () {
                        // Assertion only.
                    },
                },
                // ── Flow 3 — Change the required fields.
                {
                    // 14.0 opens an existing record read-only: switch to
                    // edit mode first.
                    content: "Click the Edit button",
                    trigger: ".o_form_button_edit:enabled",
                },
                {
                    content: "Form is now editable",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Change Name",
                    trigger: ".o_field_widget[name='name']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text TOUR Program Renamed",
                },
                {
                    content: "Change Talent Type",
                    trigger: "select.o_field_widget[name='talent_type']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text Non-Academic",
                },
                {
                    content: "Change Field",
                    trigger: ".o_field_widget[name='field_area']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text TOUR Program New Field",
                },
                // ── Flow 4 — Click Save.
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },
                // ── Post-Condition — The record is updated with the new values.
                {
                    content: "Record is saved and shows the new name",
                    trigger:
                        ".o_form_view.o_form_readonly .o_field_widget[name='name']:contains(TOUR Program Renamed)",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Record shows the new field",
                    trigger:
                        ".o_form_view.o_form_readonly .o_field_widget[name='field_area']:contains(TOUR Program New Field)",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        )
    );

    // IK: docs/school_talent_program/03-delete.md
    tour.register(
        "ssi_school_talent_development_school_talent_program_delete",
        {
            test: true,
            url: "/web",
        },
        [].concat(
            // ── Flow 1 — Open the Talent Programs menu.
            openProgramList(),
            [
                // ── Flow 2 — Open the record to delete.
                {
                    content: "Open the record",
                    trigger:
                        ".o_data_row:contains(TOUR Program Delete) .o_data_cell:first",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is open",
                    trigger: ".o_form_view",
                    run: function () {
                        // Assertion only.
                    },
                },
                // ── Flow 3 — Click Action > Delete.
                {
                    content: "Open the Action menu",
                    trigger: ".o_cp_action_menus button:contains(Action)",
                    run: function () {
                        this.$anchor[0].click();
                    },
                },
                {
                    content: "Click Delete",
                    trigger: ".o_cp_action_menus .o_menu_item a",
                    run: function () {
                        var $delete = $(".o_cp_action_menus .o_menu_item a").filter(
                            function () {
                                return $(this).text().trim() === "Delete";
                            }
                        );
                        $delete[0].click();
                    },
                },
                // ── Flow 4 — Click OK to confirm.
                {
                    content: "Confirm deletion",
                    trigger: ".modal-footer button.btn-primary",
                    in_modal: true,
                },
                // ── Post-Condition — The record is permanently removed.
                {
                    // After deleting, 14.0 may show the next record: go back
                    // to the list explicitly.
                    content: "Click the list breadcrumb to return to the list",
                    trigger:
                        ".breadcrumb-item.o_back_button a:contains(Talent Programs)",
                },
                {
                    content: "The record no longer appears in the list",
                    trigger:
                        ".o_list_view:not(:has(.o_data_row:contains(TOUR Program Delete)))",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        )
    );
});
