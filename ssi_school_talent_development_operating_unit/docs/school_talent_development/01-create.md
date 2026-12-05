# Create Talent Development

> **Module:** `ssi_school_talent_development_operating_unit`\
> **Extends:** ssi_school_talent_development — model `school_talent_development`, aksi `01-create`

## Additional Fields

When this module is installed, the create form gains one optional field:

- **Operating Unit**: The operating unit this talent development belongs to. Defaults to
  the current user's default operating unit, but may be changed while the document is in
  **Draft**. It becomes read-only as soon as the document is confirmed. Every training
  session made for this talent development takes this value and cannot change it (see
  the session's own `01-create.md` delta). The field is shown only to users in the
  **Multiple Operating Units** group.

## Modified — Record Visibility

- The Talent Development list is now filtered by operating unit for users in the
  `Operating Unit` group (implied by the `Company` data ownership group). A user only
  sees talent developments whose Operating Unit is one of their own assigned operating
  units. This is not a Flow step.
