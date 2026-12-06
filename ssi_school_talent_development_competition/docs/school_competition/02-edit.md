# Edit Competition

> **Module:** `ssi_school_talent_development_competition`\
> **Extends:** ssi_school_competition — model `school_competition`, aksi `02-edit`

## Modified Validation

- Saving a competition with a different **School** will fail if any participant line is
  linked to a talent development that belongs to another school than the new school of
  the competition. The message names the talent development and the student of the first
  participant that does not fit. Clear the **Talent Development** of that participant,
  or keep the school of the competition.
- A competition whose participants are not linked to any talent development can still
  change its school freely.
