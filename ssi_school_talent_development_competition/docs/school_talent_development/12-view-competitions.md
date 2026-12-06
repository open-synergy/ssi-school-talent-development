# View Competitions of Talent Development

> **Module:** `ssi_school_talent_development_competition`\
> **Model:** `school_talent_development`\
> **Extends:** ssi_school_talent_development — model `school_talent_development`\
> **Menu:** School > Talent Development > Talent Developments\
> **Actor:** user in group `School Competition — User`\
> **Requires:** `01-create`

## Pre-Condition

- **Module:** `ssi_school_talent_development_competition` is installed.
- **Data:** At least one competition has a participant line whose **Talent Development**
  is the talent development to view.
- **Access:** User is in group `School Competition — User`; without it the button and
  the **Competitions** tab are not shown.

## Flow

1. Open the **School > Talent Development > Talent Developments** menu.
2. Open the talent development to view.
3. Read the number on the **Competitions** smart button. It counts the different
   competitions that name this talent development. The **Competitions** tab lists the
   participant lines (competition, student, achievement and rank) and is read-only.
4. Click the **Competitions** smart button.

## Post-Condition

- The list of competitions that name this talent development is displayed. Nothing is
  changed in the talent development.
