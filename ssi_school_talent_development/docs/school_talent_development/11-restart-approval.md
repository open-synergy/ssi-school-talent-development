# Restart Talent Development Approval Process

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development`\
> **Menu:** School > Talent Development > Talent Developments\
> **Actor:** user in group `Validator` (School Talent Development)\
> **State:** `confirm` (unchanged)\
> **Requires:** `04-confirm`

## Pre-Condition

- **Record:** Status is **Waiting for Approval**.
- **Config:** An active `policy.template` grants `restart_approval_ok` for state
  `confirm` to the actor's group. This module registers that grant without any
  additional condition, so the button is shown on every document that is waiting for
  approval and no stalled document has to be prepared.
- **Access:** User is in group `Validator` (School Talent Development) and in a data
  ownership group such as `All` (School Talent Development) to see records of other
  users.

## Flow

1. Open the **School > Talent Development > Talent Developments** menu.
2. Open the talent development whose approval process needs restarting.
3. Click the **Restart Approval Process** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status stays **Waiting for Approval**.
- The existing approval records are discarded and new ones are created from the approval
  template, starting again from the first approver level.
