# Data Model (Power Apps)

Use SharePoint Lists (recommended) or Dataverse tables.

## 1) Students

Columns:

- `Title` -> Student Name (Single line text)
- `Grade` (Single line text)
- `Section` (Single line text)

## 2) Marks

Columns:

- `Title` -> Student Name
- `Subject` (Single line text)
- `Marks` (Number)
- `ExamType` (Single line text)

## 3) AcademicCalendar

Columns:

- `Title` -> Event Name
- `EventDate` (Date)
- `Description` (Multiple lines text)

## 4) Holidays

Columns:

- `Title` -> Holiday Name
- `HolidayDate` (Date)
- `Notes` (Multiple lines text)

## 5) FeeStructure

Columns:

- `Title` -> Class Name
- `TuitionFee` (Currency/Number)
- `ExamFee` (Currency/Number)
- `OtherFee` (Currency/Number)

## 6) FeeDetails

Columns:

- `Title` -> Student Name
- `ClassName` (Single line text)
- `TotalFee` (Currency/Number)
- `PaidFee` (Currency/Number)
- `BalanceFee` (Currency/Number)
