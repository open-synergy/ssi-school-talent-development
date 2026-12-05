# Restart Training Session

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development_session`\
> **Menu:** School > Talent Development > Training Sessions\
> **Actor:** user in group `School Talent Development Session / Validator`\
> **State:** `cancel` → `draft`\
> **Requires:** `06-cancel`

## Pre-Condition

- **Record:** Status is **Cancelled**.
- **Config:** An active `policy.template` for this model grants `restart_ok` for state
  `cancel` to the actor's group.
- **Access:** User is in group `School Talent Development Session / Validator`.

## Flow

1. Open the **School > Talent Development > Training Sessions** menu.
2. Open the session to restart.
3. Click the **Restart** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status returns to **Draft**.
- The coaches and the attendances can be changed again.
