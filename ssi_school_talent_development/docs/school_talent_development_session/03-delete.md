# Delete Training Session

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development_session`\
> **Menu:** School > Talent Development > Training Sessions\
> **Actor:** user in group `School Talent Development Session / User`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** Document number is still **/** (not yet generated).
- **Access:** User is in group `School Talent Development Session / User`.

## Flow

1. Open the **School > Talent Development > Training Sessions** menu.
2. Select one or more sessions to delete (check the checkbox).
3. Click **Action** > **Delete**.
4. Click **OK** to confirm.

## Post-Condition

- The selected sessions, with their coaches and attendances, are permanently removed
  from the system.
