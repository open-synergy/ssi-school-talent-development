// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_school_talent_development.school_talent_development_tour", function (
    require
) {
    "use strict";

    var tour = require("web_tour.tour");

    // Shared navigation block -- Flow 1 of every school_talent_development
    // IK: "Open the School > Talent Development > Talent Developments
    // menu." "Talent Development" is a level-2 menuitem with children, so
    // it is clicked, and the Talent Developments leaf is clicked next.
    function openDevelopmentList() {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the School app",
                trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
            },
            {
                content: "Open the Talent Development menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school_talent_development.menu_talent_development_root"]',
            },
            {
                content: "Open the Talent Developments menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school_talent_development.school_talent_development_menu"]',
            },
            {
                // Gate: wait for the TARGET action to be mounted.
                content: "Talent Developments list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Talent Developments)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];
    }

    function pickMany2one(fieldName, text) {
        return [
            {
                content: "Select the " + fieldName,
                trigger: ".o_field_many2one[name='" + fieldName + "'] input",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text " + text,
            },
            {
                content: "Pick the " + fieldName + " from the dropdown",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(" + text + ")",
                in_modal: false,
            },
        ];
    }

    function pickLineMany2one(listName, fieldName, text) {
        return [
            {
                content: "Select the " + fieldName + " of the line",
                trigger:
                    ".o_field_x2many[name='" +
                    listName +
                    "'] .o_selected_row .o_field_many2one[name='" +
                    fieldName +
                    "'] input",
                run: "text " + text,
            },
            {
                content: "Pick the " + fieldName + " of the line from the dropdown",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(" + text + ")",
                in_modal: false,
            },
        ];
    }

    // Opens the row identified by the unique program name set by
    // setUpClass. Draft developments share the placeholder number "/",
    // so the program is the only stable row key.
    function openDevelopmentByProgram(program) {
        return [
            {
                content: "Open the talent development",
                trigger: ".o_data_row:contains(" + program + ") .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open",
                trigger: ".o_form_view",
                extra_trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];
    }

    // Clicks a statusbar button, then OK on the confirmation dialog, then
    // waits for the status to settle.
    function clickWorkflowButton(buttonName, status) {
        return [
            {
                content: "Click the " + buttonName + " button",
                trigger: ".o_statusbar_buttons button[name='" + buttonName + "']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is " + status,
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='" +
                    status +
                    "'].btn-primary",
                extra_trigger: "body:not(:has(.modal))",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];
    }

    // Clicks a statusbar button that opens the reason wizard, picks the
    // reason, confirms the wizard and the stacked dialog, then waits for
    // the status to settle.
    function clickReasonWizardButton(buttonLabel, fieldName, reason, status) {
        return [
            {
                content: "Click the " + buttonLabel + " button",
                trigger: ".o_statusbar_buttons button:contains(" + buttonLabel + ")",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Wizard is open",
                trigger: ".o_field_widget[name='" + fieldName + "']",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
            {
                content: "Select the reason",
                trigger:
                    ".o_field_widget[name='" +
                    fieldName +
                    "'] .o_radio_item:contains(" +
                    reason +
                    ") input",
            },
            {
                content: "Confirm the wizard",
                trigger: ".modal-footer button[name='action_confirm']",
            },
            {
                content: "Confirm the stacked dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is " + status,
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='" +
                    status +
                    "'].btn-primary",
                extra_trigger: "body:not(:has(.modal))",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
        ];
    }

    // IK: docs/school_talent_development/01-create.md
    tour.register(
        "ssi_school_talent_development_school_talent_development_create",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Talent Developments menu.
            openDevelopmentList(),
            [
                // Flow 2 -- Click the Create button.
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

                // Flow 3 -- Fill in the header. The Program goes first;
                // the School and the Talent Type follow it.
            ],
            pickMany2one("program_id", "TOUR Create Program"),
            [
                {
                    // Gate: the onchange of the program has been applied
                    // before the next dropdown is opened.
                    content: "The School follows the Program",
                    trigger:
                        ".o_field_widget[name='school_id']:contains(TOUR STD School)",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ],
            pickMany2one("academic_year_id", "TOUR STD Year"),
            [
                {
                    content: "Fill in the Date Start",
                    trigger: ".o_field_widget[name='date_start'] input",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text 07/01/2026",
                },
                {
                    content: "Fill in the Date End",
                    trigger: ".o_field_widget[name='date_end'] input",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text 12/31/2026",
                },

                // Flow 4 -- Open the Coaches tab.
                {
                    content: "Open the Coaches tab",
                    trigger: ".o_notebook .nav-link:contains(Coaches)",
                    extra_trigger: ".o_form_view.o_form_editable",
                },

                // Flow 5 -- Add a coach line and fill it in.
                {
                    content: "Click Add a line of the coaches",
                    trigger:
                        ".o_field_x2many[name='coach_ids'] .o_field_x2many_list_row_add a",
                },
            ],
            pickLineMany2one("coach_ids", "teacher_id", "TOUR STD Teacher"),
            [
                // Flow 6 -- Open the Participants tab.
                {
                    content: "Open the Participants tab",
                    trigger: ".o_notebook .nav-link:contains(Participants)",
                },

                // Flow 7 -- Add a participant line and fill it in.
                {
                    content: "Click Add a line of the participants",
                    trigger:
                        ".o_field_x2many[name='participant_ids'] .o_field_x2many_list_row_add a",
                },
            ],
            pickLineMany2one("participant_ids", "student_id", "TOUR STD Student"),
            [
                {
                    content: "Fill in the Notes of the participant",
                    trigger:
                        ".o_field_x2many[name='participant_ids'] .o_selected_row .o_field_widget[name='notes']",
                    run: "text TOUR create note",
                },

                // Flow 8 -- Click Save.
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },

                // Post-Condition -- the record is created in Draft status
                // with its coach and participant.
                {
                    content: "Record is saved in Draft status",
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                    extra_trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "The participant is listed",
                    trigger:
                        ".o_field_one2many[name='participant_ids'] .o_data_row:contains(TOUR STD Student)",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
                {
                    content: "Open the Coaches tab of the saved record",
                    trigger: ".o_notebook .nav-link:contains(Coaches)",
                },
                {
                    content: "The coach is listed",
                    trigger:
                        ".o_field_one2many[name='coach_ids'] .o_data_row:contains(TOUR STD Teacher)",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ]
        )
    );

    // IK: docs/school_talent_development/02-edit.md
    tour.register(
        "ssi_school_talent_development_school_talent_development_edit",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Talent Developments menu.
            openDevelopmentList(),
            // Flow 2 -- Open the record to edit.
            openDevelopmentByProgram("TOUR Edit Program"),
            [
                // Flow 2 -- Click Edit.
                {
                    content: "Click Edit",
                    trigger: ".o_form_button_edit:enabled",
                },
                {
                    content: "Form is now editable",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },

                // Flow 3 -- Change a header field: the Date End.
                {
                    content: "Change the Date End",
                    trigger: ".o_field_widget[name='date_end'] input",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: "text 12/15/2026",
                },

                // Flow 4 -- Open the Coaches tab and change the Role of a
                // line.
                {
                    content: "Open the Coaches tab",
                    trigger: ".o_notebook .nav-link:contains(Coaches)",
                },
                {
                    content: "Click the coach line",
                    trigger:
                        ".o_field_x2many[name='coach_ids'] .o_data_row:contains(TOUR STD Teacher) .o_data_cell:first",
                },
                {
                    content: "Change the Role of the coach line",
                    trigger:
                        ".o_field_x2many[name='coach_ids'] .o_selected_row .o_field_widget[name='role']",
                    run: "text TOUR Head Coach",
                },

                // Flow 4 -- Open the Participants tab and change the Notes
                // of a line.
                {
                    content: "Open the Participants tab",
                    trigger: ".o_notebook .nav-link:contains(Participants)",
                },
                {
                    content: "Click the participant line",
                    trigger:
                        ".o_field_x2many[name='participant_ids'] .o_data_row:contains(TOUR STD Student) .o_data_cell:first",
                },
                {
                    content: "Change the Notes of the participant line",
                    trigger:
                        ".o_field_x2many[name='participant_ids'] .o_selected_row .o_field_widget[name='notes']",
                    run: "text TOUR edited note",
                },

                // Flow 5 -- Click Save.
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },

                // Post-Condition -- the changes are saved, the record
                // stays in Draft status.
                {
                    content: "The changes are saved",
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                    extra_trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ]
        )
    );

    // IK: docs/school_talent_development/03-delete.md
    tour.register(
        "ssi_school_talent_development_school_talent_development_delete",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Talent Developments menu.
            openDevelopmentList(),
            // Flow 2 -- Find and open the record to delete.
            openDevelopmentByProgram("TOUR Delete Program"),
            [
                // Flow 3 -- Click Action and choose Delete.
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
                        var $item = $(".o_cp_action_menus .o_menu_item a").filter(
                            function () {
                                return $(this).text().trim() === "Delete";
                            }
                        );
                        $item[0].click();
                    },
                },

                // Flow 4 -- Click OK to confirm.
                {
                    content: "Confirm the deletion",
                    trigger: ".modal-footer button.btn-primary",
                    in_modal: true,
                },

                // Post-Condition -- the record is no longer listed. The 14.0
                // form may show the next record, so go back to the list.
                {
                    content: "Click the list breadcrumb to return to the list",
                    trigger:
                        ".breadcrumb-item.o_back_button a:contains(Talent Developments)",
                    extra_trigger: "body:not(:has(.modal))",
                },
                {
                    content: "The deleted development is no longer listed",
                    trigger:
                        ".o_list_view:not(:has(.o_data_row:contains(TOUR Delete Program)))",
                    run: function () {
                        // Assertion only; do not trigger the default click action.
                    },
                },
            ]
        )
    );

    // IK: docs/school_talent_development/04-confirm.md
    tour.register(
        "ssi_school_talent_development_school_talent_development_confirm",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Talent Developments menu.
            openDevelopmentList(),
            // Flow 2 -- Open the talent development to confirm.
            openDevelopmentByProgram("TOUR Confirm Program"),
            // Flow 3-4 -- Click the button, then OK on the dialog; the
            // Post-Condition is the new status on the statusbar.
            clickWorkflowButton("action_confirm", "confirm")
        )
    );

    // IK: docs/school_talent_development/05-approve.md
    tour.register(
        "ssi_school_talent_development_school_talent_development_approve",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Talent Developments menu.
            openDevelopmentList(),
            // Flow 2 -- Open the talent development to approve.
            openDevelopmentByProgram("TOUR Approve Program"),
            // Flow 3-4 -- Click the button, then OK on the dialog; the
            // Post-Condition is the new status on the statusbar.
            clickWorkflowButton("action_approve_approval", "open")
        )
    );

    // IK: docs/school_talent_development/06-reject.md
    tour.register(
        "ssi_school_talent_development_school_talent_development_reject",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Talent Developments menu.
            openDevelopmentList(),
            // Flow 2 -- Open the talent development to reject.
            openDevelopmentByProgram("TOUR Reject Program"),
            // Flow 3-4 -- Click the button, then OK on the dialog; the
            // Post-Condition is the new status on the statusbar.
            clickWorkflowButton("action_reject_approval", "reject")
        )
    );

    // IK: docs/school_talent_development/07-finish.md
    tour.register(
        "ssi_school_talent_development_school_talent_development_finish",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Talent Developments menu.
            openDevelopmentList(),
            // Flow 2 -- Open the talent development to finish.
            openDevelopmentByProgram("TOUR Finish Program"),
            // Flow 3-4 -- Click the button, then OK on the dialog; the
            // Post-Condition is the new status on the statusbar.
            clickWorkflowButton("action_done", "done")
        )
    );

    // IK: docs/school_talent_development/08-terminate.md
    tour.register(
        "ssi_school_talent_development_school_talent_development_terminate",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Talent Developments menu.
            openDevelopmentList(),
            // Flow 2 -- Open the talent development to terminate.
            openDevelopmentByProgram("TOUR Terminate Program"),
            // Flow 3-6 -- Click Terminate, select the reason, click
            // Confirm and OK; the Post-Condition is the new status.
            clickReasonWizardButton(
                "Terminate",
                "terminate_reason_id",
                "Tour STD Terminate Reason",
                "terminate"
            )
        )
    );

    // IK: docs/school_talent_development/09-cancel.md
    tour.register(
        "ssi_school_talent_development_school_talent_development_cancel",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Talent Developments menu.
            openDevelopmentList(),
            // Flow 2 -- Open the talent development to cancel.
            openDevelopmentByProgram("TOUR Cancel Program"),
            // Flow 3-6 -- Click Cancel, select the reason, click Confirm
            // and OK; the Post-Condition is the new status.
            clickReasonWizardButton(
                "Cancel",
                "cancel_reason_id",
                "Tour STD Cancel Reason",
                "cancel"
            )
        )
    );

    // IK: docs/school_talent_development/10-restart.md
    tour.register(
        "ssi_school_talent_development_school_talent_development_restart",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Talent Developments menu.
            openDevelopmentList(),
            // Flow 2 -- Open the talent development to restart.
            openDevelopmentByProgram("TOUR Restart Program"),
            // Flow 3-4 -- Click the button, then OK on the dialog; the
            // Post-Condition is the new status on the statusbar.
            clickWorkflowButton("action_restart", "draft")
        )
    );

    // IK: docs/school_talent_development/11-restart-approval.md
    tour.register(
        "ssi_school_talent_development_school_talent_development_restart_approval",
        {test: true, url: "/web"},
        [].concat(
            // Flow 1 -- Open the Talent Developments menu.
            openDevelopmentList(),
            // Flow 2 -- Open the talent development whose approval
            // process needs restarting.
            openDevelopmentByProgram("TOUR Reapprove Program"),
            // Flow 3-4 -- Click Restart Approval Process, then OK on the
            // dialog; the Post-Condition is that the status stays Waiting
            // for Approval.
            clickWorkflowButton("action_reload_approval_template", "confirm")
        )
    );
});
