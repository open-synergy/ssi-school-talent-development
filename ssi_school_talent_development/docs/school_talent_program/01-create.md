# Create Talent Program

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_program`\
> **Menu:** School > Talent Development (Configuration) > Talent Programs\
> **Actor:** user in group `School Talent Program`\
> **Active:** `—` → `true`

## Pre-Condition

- **Data:** At least one **School** record exists.
- **Data:** At least one **Teacher** record exists, if default coaches will be assigned.
- **Access:** User is in group `School Talent Program` (category **School Talent
  Program**).

## Flow

1. Open the **School > Talent Development (Configuration) > Talent Programs** menu.
2. Click the **Create** button. **(16.0 and later: "New")**
3. Fill in the required fields:
   - **Name** _(required)_: The name of the talent program, for example "Mathematics
     Olympiad".
   - **Code** _(required)_: Type a unique identifier, or leave it as **/** if no unique
     identifier is needed.
   - **School** _(required)_: The school that runs this program.
   - **Talent Type** _(required)_: Select **Academic** or **Non-Academic**.
   - **Field** _(required)_: The field of achievement the program coaches, for example
     badminton.
   - **Default Coaches**: The teachers who usually coach this program. They are offered
     as the coaches of a new talent development of the program. Optional.
   - **Description**: Free-form description of the program. Optional.
4. Click **Save**.

## Post-Condition

- A new Talent Program record is created and active.
