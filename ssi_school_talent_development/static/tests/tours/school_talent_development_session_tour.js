// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define(
    "ssi_school_talent_development.school_talent_development_session_tour",
    function (require) {
        "use strict";

        var tour = require("web_tour.tour");

        // Flow 1 of every IK of school_talent_development_session: "Open the
        // School > Talent Development > Training Sessions menu." "Talent
        // Development" is a level-2 menu with children, so it is a clickable
        // section of the School app and gets its own step.
        function openSessionList() {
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
                    content: "Open the Training Sessions menu",
                    trigger:
                        '.o_menu_sections [data-menu-xmlid="ssi_school_talent_development.school_talent_development_session_menu"]',
                },
                {
                    // Gate: wait for the TARGET action to be mounted.
                    content: "Training Sessions list is displayed",
                    trigger:
                        ".o_control_panel .breadcrumb-item.active:contains(Training Sessions)",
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
                    run: "text " + text,
                },
                {
                    content: "Pick the " + fieldName + " from the dropdown",
                    trigger: ".ui-autocomplete .ui-menu-item a:contains(" + text + ")",
                    in_modal: false,
                },
            ];
        }

        function pickLineMany2one(fieldName, text) {
            return [
                {
                    content: "Select the " + fieldName + " of the line",
                    trigger:
                        ".o_selected_row .o_field_many2one[name='" +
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

        // Opens the row identified by the unique topic set by setUpClass.
        // Draft sessions share the placeholder number, so the topic is the
        // only stable row key.
        function openSessionByTopic(topic) {
            return [
                {
                    content: "Open the session",
                    trigger: ".o_data_row:contains(" + topic + ") .o_data_cell:first",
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

        // Opens a notebook tab of the form.
        function openTab(label) {
            return [
                {
                    content: "Open the " + label + " tab",
                    trigger: ".o_notebook .nav-link:contains(" + label + ")",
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
                    trigger:
                        ".o_statusbar_buttons button:contains(" + buttonLabel + ")",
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
                        "'] label:contains(" +
                        reason +
                        ")",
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

        // IK: docs/school_talent_development_session/01-create.md
        tour.register(
            "ssi_school_talent_development_school_talent_development_session_create",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Training Sessions menu.
                openSessionList(),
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

                    // Flow 3 -- Fill in the header fields.
                ],
                pickMany2one("development_id", "TOUR STS Development"),
                [
                    {
                        content: "Fill in the Topic",
                        trigger: ".o_field_widget[name='topic']",
                        run: "text TOUR Create Topic",
                    },
                    {
                        content: "Fill in the Location",
                        trigger: ".o_field_widget[name='location']",
                        run: "text TOUR Hall",
                    },
                    {
                        content: "Fill in the Date",
                        trigger: ".o_field_widget[name='date'] input",
                        run: "text 08/01/2026",
                    },
                    {
                        content: "Fill in the Time Start",
                        trigger: ".o_field_widget[name='time_start']",
                        run: "text 15:00",
                    },
                    {
                        content: "Fill in the Time End",
                        trigger: ".o_field_widget[name='time_end']",
                        run: "text 17:00",
                    },
                ],
                // Flow 4 -- On the Coaches tab, add a coach line.
                openTab("Coaches"),
                [
                    {
                        content: "Click Add a line",
                        trigger:
                            ".o_field_x2many[name='coach_ids'] .o_field_x2many_list_row_add a",
                    },
                ],
                pickLineMany2one("teacher_id", "TOUR STS Teacher"),
                // Flow 5 -- On the Description tab, type a description.
                openTab("Description"),
                [
                    {
                        content: "Type the Description",
                        trigger: ".o_field_widget[name='description']",
                        run: "text TOUR description",
                    },

                    // Flow 6 -- Click Save.
                    {
                        content: "Save the record",
                        trigger: ".o_form_button_save",
                    },

                    // Post-Condition -- the session is created in Draft.
                    {
                        content: "Record is saved in Draft",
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

        // IK: docs/school_talent_development_session/02-edit.md
        tour.register(
            "ssi_school_talent_development_school_talent_development_session_edit",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Training Sessions menu.
                openSessionList(),
                // Flow 2 -- Find and open the session to edit.
                openSessionByTopic("TOUR Edit Topic"),
                [
                    // The opened record is read-only; Edit makes the
                    // Flow 3-6 changes possible.
                    {
                        content: "Click the Edit button",
                        trigger: ".o_form_button_edit:enabled",
                    },
                    {
                        content: "Form is now editable",
                        trigger: ".o_form_view.o_form_editable",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },

                    // Flow 3 -- Change the header fields.
                    {
                        content: "Change the Topic",
                        trigger: ".o_field_widget[name='topic']",
                        run: "text TOUR Edit Topic Changed",
                    },
                    {
                        content: "Change the Location",
                        trigger: ".o_field_widget[name='location']",
                        run: "text TOUR Other Hall",
                    },
                    {
                        content: "Change the Date",
                        trigger: ".o_field_widget[name='date'] input",
                        run: "text 08/15/2026",
                    },
                    {
                        content: "Change the Time Start",
                        trigger: ".o_field_widget[name='time_start']",
                        run: "text 13:00",
                    },
                    {
                        content: "Change the Time End",
                        trigger: ".o_field_widget[name='time_end']",
                        run: "text 15:00",
                    },
                ],
                // Flow 4 -- On the Attendances tab, set the attendance.
                openTab("Attendances"),
                [
                    {
                        content: "Click the Attendance cell of the line",
                        trigger:
                            ".o_field_one2many[name='attendance_ids'] .o_data_row:contains(TOUR STS Student) .o_data_cell:eq(2)",
                    },
                    {
                        content: "Select Absent",
                        trigger:
                            ".o_selected_row select.o_field_widget[name='attendance_state']",
                        run: "text Absent",
                    },
                    {
                        content: "Type a Note",
                        trigger: ".o_selected_row .o_field_widget[name='note']",
                        run: "text TOUR note",
                    },
                ],
                // Flow 5 -- On the Coaches tab, add a coach.
                openTab("Coaches"),
                [
                    {
                        content: "Click Add a line",
                        trigger:
                            ".o_field_x2many[name='coach_ids'] .o_field_x2many_list_row_add a",
                    },
                ],
                pickLineMany2one("teacher_id", "TOUR STS Teacher"),
                [
                    // Flow 6 -- Click Save.
                    {
                        content: "Save the record",
                        trigger: ".o_form_button_save",
                    },

                    // Post-Condition -- the session is updated and saved.
                    {
                        content: "Record is saved",
                        trigger: ".o_form_view.o_form_readonly",
                        extra_trigger:
                            ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },
                ]
            )
        );

        // IK: docs/school_talent_development_session/03-delete.md
        tour.register(
            "ssi_school_talent_development_school_talent_development_session_delete",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Training Sessions menu.
                openSessionList(),
                [
                    // Flow 2 -- Select the session to delete.
                    {
                        content: "Check the checkbox of the session",
                        trigger:
                            ".o_data_row:contains(TOUR Delete Topic) .o_list_record_selector input",
                        extra_trigger: ".o_list_view",
                        run: function () {
                            this.$anchor[0].click();
                        },
                    },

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

                    // Post-Condition -- the session is gone from the list.
                    {
                        content: "The session is removed from the list",
                        trigger:
                            ".o_list_view:not(:has(.o_data_row:contains(TOUR Delete Topic)))",
                        extra_trigger: "body:not(:has(.modal))",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },
                ]
            )
        );

        // IK: docs/school_talent_development_session/04-load-participants.md
        tour.register(
            "ssi_school_talent_development_school_talent_development_session_load_participants",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Training Sessions menu.
                openSessionList(),
                // Flow 2 -- Open the session whose attendance is filled.
                openSessionByTopic("TOUR Load Topic"),
                [
                    // Flow 3 -- Click the Load Participants button.
                    {
                        content: "Click Load Participants",
                        trigger:
                            ".o_statusbar_buttons button[name='action_load_participants']",
                        extra_trigger: ".o_form_view",
                    },
                ],
                // Flow 4 -- Open the Attendances tab and check the lines.
                openTab("Attendances"),
                [
                    {
                        // Gate: the session had no line before the click, so
                        // the line proves the button ran.
                        content: "The participant has an attendance line",
                        trigger:
                            ".o_field_one2many[name='attendance_ids'] .o_data_row:contains(TOUR STS Student)",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },

                    // Flow 5 -- Change the Attendance, then click Save.
                    {
                        content: "Click the Edit button",
                        trigger: ".o_form_button_edit:enabled",
                    },
                    {
                        content: "Form is now editable",
                        trigger: ".o_form_view.o_form_editable",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },
                    {
                        content: "Click the Attendance cell of the line",
                        trigger:
                            ".o_field_one2many[name='attendance_ids'] .o_data_row:contains(TOUR STS Student) .o_data_cell:eq(2)",
                    },
                    {
                        content: "Select Absent",
                        trigger:
                            ".o_selected_row select.o_field_widget[name='attendance_state']",
                        run: "text Absent",
                    },
                    {
                        content: "Save the record",
                        trigger: ".o_form_button_save",
                    },

                    // Post-Condition -- the line exists for the participant.
                    {
                        content: "Record is saved with the attendance line",
                        trigger:
                            ".o_field_one2many[name='attendance_ids'] .o_data_row:contains(TOUR STS Student)",
                        extra_trigger: ".o_form_view.o_form_readonly",
                        run: function () {
                            // Assertion only; do not trigger the default click action.
                        },
                    },
                ]
            )
        );

        // IK: docs/school_talent_development_session/05-done.md
        tour.register(
            "ssi_school_talent_development_school_talent_development_session_done",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Training Sessions menu.
                openSessionList(),
                // Flow 2 -- Open the session to finish.
                openSessionByTopic("TOUR Done Topic"),
                // Flow 3-4 -- Click Done, then OK on the dialog; the
                // Post-Condition is the new status on the statusbar.
                clickWorkflowButton("action_done", "done")
            )
        );

        // IK: docs/school_talent_development_session/06-cancel.md
        tour.register(
            "ssi_school_talent_development_school_talent_development_session_cancel",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Training Sessions menu.
                openSessionList(),
                // Flow 2 -- Open the session to cancel.
                openSessionByTopic("TOUR Cancel Topic"),
                // Flow 3-6 -- Click Cancel, select the reason, click Confirm
                // and OK; the Post-Condition is the new status.
                clickReasonWizardButton(
                    "Cancel",
                    "cancel_reason_id",
                    "TOUR STS Cancel Reason",
                    "cancel"
                )
            )
        );

        // IK: docs/school_talent_development_session/07-restart.md
        tour.register(
            "ssi_school_talent_development_school_talent_development_session_restart",
            {test: true, url: "/web"},
            [].concat(
                // Flow 1 -- Open the Training Sessions menu.
                openSessionList(),
                // Flow 2 -- Open the session to restart.
                openSessionByTopic("TOUR Restart Topic"),
                // Flow 3-4 -- Click Restart, then OK on the dialog; the
                // Post-Condition is the new status on the statusbar.
                clickWorkflowButton("action_restart", "draft")
            )
        );
    }
);
