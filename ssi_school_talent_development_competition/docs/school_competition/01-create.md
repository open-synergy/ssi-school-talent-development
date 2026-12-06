# Create Competition

> **Module:** `ssi_school_talent_development_competition`\
> **Extends:** ssi_school_competition — model `school_competition`, aksi `01-create`

## Additional Pre-Condition

- **Module:** `ssi_school_talent_development_competition` is installed.
- **Data:** To link a participant, a talent development of the same school exists in
  status **On Progress** or **Finished**, and the student takes part in it.

## Additional Fields

On the **Participants** tab, each line gains one optional column:

- **Talent Development**: The talent development the student trained in before the
  competition. Leave it empty when the student did not come from a talent development;
  the competition stays valid without it. The list offers only talent developments of
  the school of the competition, in status **On Progress** or **Finished**, in which the
  chosen student takes part. The value is saved only when the student is a participant
  of that talent development and its school is the school of the competition; otherwise
  the record is refused. The column can be changed only while the competition is in
  **Draft**, like the other participant fields.
