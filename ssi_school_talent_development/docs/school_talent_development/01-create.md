# Create Talent Development

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development`\
> **Menu:** School > Talent Development > Talent Developments\
> **Actor:** user in group `User` (School Talent Development)\
> **State:** `—` → `draft`

## Pre-Condition

- **Data:** A **Talent Program** exists. Its **School** and **Talent Type** are taken
  from the program.
- **Data:** The **Academic Year** the development is executed in exists. When the
  development is limited to one term, an **Academic Term** of that year exists.
- **Data:** Every **Teacher** who coaches, every external coach (a partner) and every
  **Student** who takes part exists.
- **Config:** An active `policy.template` and an active `approval.template` exist for
  this model, so the buttons of the next steps appear. They are needed from the
  confirmation on, not to save the draft.
- **Access:** User is in group `User` (School Talent Development) and in a data
  ownership group such as `All` (School Talent Development) to see records of other
  users.

## Flow

1. Open the **School > Talent Development > Talent Developments** menu.
2. Click the **Create** button. **(16.0 and later: "New")**
3. Fill in the header:
   - **Program** _(required)_: Select the talent program. **School** and **Talent Type**
     are filled from the program. When the **Coaches** tab is still empty, one coach
     line is made for each default teacher of the program.
   - **Academic Year** _(required)_: Select the academic year.
   - **Academic Term**: Optionally select a term. Only terms of the selected academic
     year are offered.
   - **Date Start** _(required)_: Enter the first day.
   - **Date End** _(required)_: Enter the last day. It cannot be before the first day.
4. Open the **Coaches** tab.
5. Click **Add a line** for each coach that is not filled in yet, and fill in the line:
   - **Teacher**: Select the school teacher who coaches.
   - **External Coach**: Select the partner who coaches when the coach is not a school
     teacher. Fill in exactly one of **Teacher** and **External Coach**.
   - **Role**: Enter the role of the coach. It defaults to **Coach**.
6. Open the **Participants** tab.
7. Click **Add a line** for each student, and fill in the line:
   - **Student** _(required)_: Select the student. A student can take part only once.
   - **Homeroom**: It is filled from the active enrollment of the student. Change it
     only when it is empty or wrong.
   - **Notes**: Enter free-form notes.
8. Click **Save**.

## Post-Condition

- A new Talent Development record is created in **Draft** status, with its coaches and
  participants.
- The document number stays `/` until the development is approved.
- The **Training Sessions** tab is shown only to users in the Training Session group
  (Viewer, User or Validator); other users do not see it. When shown, it is empty and
  read-only; sessions are made only when the development is **On Progress**.
- Saving is rejected when the **Date End** is before the **Date Start**, when the
  **Academic Term** belongs to another academic year, when a coach line has both or
  neither of **Teacher** and **External Coach**, or when a student is listed twice.
