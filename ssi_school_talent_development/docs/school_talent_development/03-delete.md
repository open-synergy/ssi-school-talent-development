# Delete Talent Development

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development`\
> **Menu:** School > Talent Development > Talent Developments\
> **Actor:** user in group `User` (School Talent Development)\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Record:** Document number is still `/` (not yet generated).
- **Access:** User is in group `User` (School Talent Development) and in a data
  ownership group such as `All` (School Talent Development) to see records of other
  users.

## Flow

1. Open the **School > Talent Development > Talent Developments** menu.
2. Find and open the record to delete.
3. Click **Action** > **Delete**.
4. Click **OK** to confirm.

## Post-Condition

- The Talent Development and its coaches and participants are permanently removed from
  the system.
- A development that is not in **Draft** status cannot be deleted; the deletion is
  refused with an error message. Cancel and restart it first.
