# Approve Talent Development

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development`\
> **Menu:** School > Talent Development > Talent Developments\
> **Actor:** approver of the approval level\
> **State:** `confirm` → `open`\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` grants `approve_ok` for state `confirm`; the
  actor is an active approver of the document.
- **Config:** An active `sequence.template` for this model exists, so the document
  number can be generated when the development opens.
- **Access:** User is the active approver (the approval template selects the group
  `Validator` (School Talent Development)).

## Flow

1. Open the **School > Talent Development > Talent Developments** menu.
2. Open the talent development to approve.
3. Click the **Approve** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **On Progress**, shown on the statusbar, when every approval level
  is fulfilled.
- A document number such as `STD/<year>/000001` is assigned.
- Training sessions can now be made for the development.
