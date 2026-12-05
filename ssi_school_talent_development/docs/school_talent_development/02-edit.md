# Edit Talent Development

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development`\
> **Menu:** School > Talent Development > Talent Developments\
> **Actor:** user in group `User` (School Talent Development)\
> **State:** `draft` (unchanged)\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**. The header fields, the **Coaches** and the
  **Participants** are read-only in any other status; restart the development first.
- **Access:** User is in group `User` (School Talent Development) and in a data
  ownership group such as `All` (School Talent Development) to see records of other
  users.

## Flow

1. Open the **School > Talent Development > Talent Developments** menu.
2. Find and open the record to edit, then click **Edit**.
3. Change a header field, for example **Date End**.
4. Open the **Coaches** tab and change the **Role** of a line, or open the
   **Participants** tab and change the **Notes** of a line.
5. Click **Save**.

## Post-Condition

- The changes are saved.
- Changing the **Program** while the **Coaches** tab already has lines leaves the lines
  as they are; the default teachers of the new program are offered only when the tab is
  empty.
- Changing, adding or deleting a coach or a participant of a development that is not in
  **Draft** status is rejected with an error message.
