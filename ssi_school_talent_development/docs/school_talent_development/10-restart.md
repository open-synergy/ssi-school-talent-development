# Restart Talent Development

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development`\
> **Menu:** School > Talent Development > Talent Developments\
> **Actor:** user in group `Validator` (School Talent Development)\
> **State:** `cancel` | `reject` → `draft`\
> **Requires:** `09-cancel`

## Pre-Condition

- **Record:** Status is **Cancelled** or **Rejected**.
- **Config:** An active `policy.template` grants `restart_ok` for that state to the
  actor's group.
- **Access:** User is in group `Validator` (School Talent Development) and in a data
  ownership group such as `All` (School Talent Development) to see records of other
  users.

## Flow

1. Open the **School > Talent Development > Talent Developments** menu.
2. Open the talent development to restart.
3. Click the **Restart** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status returns to **Draft**, and the header, the coaches and the participants can be
  changed again.
