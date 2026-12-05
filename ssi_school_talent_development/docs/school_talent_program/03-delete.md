# Delete Talent Program

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_program`\
> **Menu:** School > Talent Development (Configuration) > Talent Programs\
> **Actor:** user in group `School Talent Program`\
> **Requires:** `01-create`

## Pre-Condition

- **Data:** No Talent Development document refers to this program (deleting a program
  still referenced by a talent development is rejected by the database).
- **Access:** User is in group `School Talent Program` (category **School Talent
  Program**).

## Flow

1. Open the **School > Talent Development (Configuration) > Talent Programs** menu.
2. Open the record to delete.
3. Click **Action** > **Delete**.
4. Click **OK** to confirm.

## Post-Condition

- The record is permanently removed from the system.
