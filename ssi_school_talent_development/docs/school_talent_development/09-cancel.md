# Cancel Talent Development

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development`\
> **Menu:** School > Talent Development > Talent Developments\
> **Actor:** user in group `Validator` (School Talent Development)\
> **State:** `draft` | `confirm` | `reject` → `cancel`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**, **Waiting for Approval** or **Rejected**. A
  development that is **On Progress** is terminated instead.
- **Config:** An active `policy.template` grants `cancel_ok` for that state to the
  actor's group.
- **Data:** A **Cancel Reason** that can be used for this model exists.
- **Access:** User is in group `Validator` (School Talent Development) and in a data
  ownership group such as `All` (School Talent Development) to see records of other
  users.

## Flow

1. Open the **School > Talent Development > Talent Developments** menu.
2. Open the talent development to cancel.
3. Click the **Cancel** button.
4. In the wizard that appears, select the **Reason**.
5. Click **Confirm**.
6. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Cancelled**, shown on the statusbar, with the reason.
- The development can be made editable again by restarting it.
