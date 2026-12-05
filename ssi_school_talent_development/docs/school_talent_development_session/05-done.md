# Finish Training Session

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development_session`\
> **Menu:** School > Talent Development > Training Sessions\
> **Actor:** user in group `School Talent Development Session / User`\
> **State:** `draft` → `done`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** The talent development of the session is **Open**. Finishing is rejected
  otherwise.
- **Config:** An active `policy.template` for this model grants `done_ok` for state
  `draft` to the actor's group.
- **Config:** An active `sequence.template` exists for this model.
- **Access:** User is in group `School Talent Development Session / User`.

## Flow

1. Open the **School > Talent Development > Training Sessions** menu.
2. Open the session to finish.
3. Click the **Done** button.
4. Click **OK** on the confirmation dialog.

## Post-Condition

- Status changes to **Done** and the document number is generated (format
  `STS/<year>/<number>`).
- The session is locked: its coaches and attendances cannot be changed until the session
  is cancelled and restarted.
