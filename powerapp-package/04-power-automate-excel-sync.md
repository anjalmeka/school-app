# Power Automate Flow (Optional Excel Sync)

Use this only if you still need one Excel report file.

Target file:

- `school_data.xlsx` stored in OneDrive or SharePoint

## Flow design

Create one flow per list (or one combined flow):

Trigger:

- When an item is created or modified (SharePoint)

Actions:

1. List rows present in table (Excel)
2. Check if row with matching ID exists
3. If exists -> Update a row
4. If not exists -> Add a row

Also create delete flow:

- Trigger: When an item is deleted
- Action: Delete matching row from Excel table

## Recommended

Power Apps should use SharePoint/Dataverse as source of truth.
Excel should be output/reporting only.
