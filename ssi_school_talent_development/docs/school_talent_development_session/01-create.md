# Create Training Session

> **Module:** `ssi_school_talent_development`\
> **Model:** `school_talent_development_session`\
> **Menu:** School > Talent Development > Training Sessions\
> **Actor:** user in group `School Talent Development Session / User`\
> **State:** `—` → `draft`

## Pre-Condition

- **Record:** A **Talent Development** exists with status **Open**. A session cannot be
  made for a talent development in any other status.
- **Access:** User is in group `School Talent Development Session / User`.

## Flow

1. Open the **School > Talent Development > Training Sessions** menu.
2. Click the **Create** button. **(16.0 and later: "New")**
3. Fill in the header fields:
   - **Talent Development** _(required)_: Select the talent development the session
     belongs to. Only open talent developments are offered.
   - **Topic** _(required)_: The topic that is trained in the session.
   - **Location**: The place where the session is held. Optional.
   - **Date** _(required)_: The day of the session. It must be between the first and the
     last day of the talent development.
   - **Time Start**: The hour the session starts, for example 15:00. Optional.
   - **Time End**: The hour the session ends. It must be after **Time Start**.
4. On the **Coaches** tab, add the coaches who run the session. Optional, and they can
   be changed while the session is a draft. Repeat the following steps as many times as
   needed:
   - Click **Add a line**.
   - Fill in each line with either one of:
     - **Teacher**: The school teacher who runs the session.
     - **Contact**: A person or institution that is not a school teacher. Never fill
       both **Teacher** and **Contact**.
5. On the **Description** tab, type a free-form description. Optional.
6. Click **Save**.

## Post-Condition

- A new training session is created in **Draft** status.
- The document number is still **/**. It is generated when the session is finished.
