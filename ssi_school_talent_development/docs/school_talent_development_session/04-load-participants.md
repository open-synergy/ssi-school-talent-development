# Load Participants Training Session

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development_session`\
> **Menu:** School > Talent Development > Training Sessions\
> **Actor:** user in group `School Talent Development Session / User`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**.
- **Data:** The talent development of the session has at least one participant.
- **Access:** User is in group `School Talent Development Session / User`.

## Flow

1. Open the **School > Talent Development > Training Sessions** menu.
2. Open the session whose attendance will be filled.
3. Click the **Load Participants** button in the form header.
4. Open the **Attendances** tab and check the lines. Each participant of the talent
   development now has one line with **Attendance** set to **Present**.
5. Change the **Attendance** of absent participants to **Absent**, **Excused** or
   **Late**, then click **Save**.

## Post-Condition

- One attendance line exists for each participant of the talent development.
- Participants that already had a line are skipped, so the button can be clicked again
  without duplicating lines. Existing lines keep their attendance and note.
