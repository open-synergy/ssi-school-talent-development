# Reject Talent Development

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development`\
> **Menu:** School > Talent Development > Talent Developments\
> **Actor:** approver on the pending approval level\
> **State:** `confirm` → `reject`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` grants `reject_ok` for state `confirm`; the
  actor is an active approver of the document.
- **Access:** User is registered as an approver on the approval level that is currently
  **pending**.

## Flow

1. Open the **School > Talent Development > Talent Developments** menu.
2. Open the talent development to reject.
3. Click the **Reject** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Rejected**, shown on the statusbar.
- The coaches and the participants are untouched. Restart the development to change them
  again.
