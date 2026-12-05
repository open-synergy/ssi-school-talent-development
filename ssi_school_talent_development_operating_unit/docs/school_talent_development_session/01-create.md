# Create Training Session

> **Module:** `ssi_school_talent_development_operating_unit`\
> **Extends:** ssi_school_talent_development — model `school_talent_development_session`,
> aksi `01-create`

## Additional Fields

When this module is installed, the create form gains one read-only field:

- **Operating Unit**: The operating unit of the **Talent Development** selected for the
  session. It is filled in as soon as the talent development is selected and cannot be
  changed on the session; change it on the talent development instead. The field is
  shown only to users in the **Multiple Operating Units** group.

## Modified — Record Visibility

- The Training Session list is now filtered by operating unit for users in the
  `Operating Unit` group (implied by the `Company` data ownership group of the talent
  development). A user only sees training sessions whose Operating Unit is one of their
  own assigned operating units. This is not a Flow step.
