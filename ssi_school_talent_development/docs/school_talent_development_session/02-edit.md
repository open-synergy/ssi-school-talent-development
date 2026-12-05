# Edit Training Session

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development_session`\
> **Menu:** School > Talent Development > Training Sessions\
> **Actor:** user in group `School Talent Development Session / User`\
> **Requires:** `01-create`

## Pre-Condition

- **Record:** Status is **Draft**. In other statuses the fields, the coaches and the
  attendances are read-only.
- **Record:** The talent development of the session is **Open**.
- **Access:** User is in group `School Talent Development Session / User`.

## Flow

1. Open the **School > Talent Development > Training Sessions** menu.
2. Find and open the session to edit.
3. Change the header fields (topic, location, date, time start, time end) as needed. The
   date must stay between the first and the last day of the talent development, and the
   time end must stay after the time start.
4. On the **Attendances** tab, set the attendance of each participant:
   1. Click the **Attendance** cell of a line.
   2. Select **Present**, **Absent**, **Excused** or **Late**.
   3. Type a **Note**. Optional.
5. On the **Coaches** tab, add or remove coaches. Each coach is either a teacher or a
   contact.
6. Click **Save**.

## Post-Condition

- The session is updated with the new values.
