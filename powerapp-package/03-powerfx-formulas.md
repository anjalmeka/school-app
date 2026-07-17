# Power Fx Formulas (Copy-Paste)

## App OnStart

```powerfx
Refresh(Students);
Refresh(Marks);
Refresh(AcademicCalendar);
Refresh(Holidays);
Refresh(FeeStructure);
Refresh(FeeDetails);
Set(varEditMode, false);
Set(varCurrentRecord, Blank());
```

## Students screen

### Gallery Items

```powerfx
SortByColumns(
    Filter(Students, IsBlank(txtSearchStudents.Text) || StartsWith(Title, txtSearchStudents.Text)),
    "ID",
    Descending
)
```

### Save button OnSelect

```powerfx
Patch(
    Students,
    If(varEditMode, varCurrentRecord, Defaults(Students)),
    {
        Title: txtStudentName.Text,
        Grade: txtGrade.Text,
        Section: txtSection.Text
    }
);
Set(varEditMode, false);
Set(varCurrentRecord, Blank());
Reset(txtStudentName); Reset(txtGrade); Reset(txtSection);
Refresh(Students);
Notify("Student saved successfully", NotificationType.Success);
```

### Edit icon OnSelect

```powerfx
Set(varEditMode, true);
Set(varCurrentRecord, ThisItem);
Set(txtStudentName.Default, ThisItem.Title);
Set(txtGrade.Default, ThisItem.Grade);
Set(txtSection.Default, ThisItem.Section);
```

### Delete icon OnSelect

```powerfx
Remove(Students, ThisItem);
Refresh(Students);
Notify("Student deleted", NotificationType.Success);
```

## Marks screen (same pattern)

Use data source `Marks` and fields:

- `Title` (Student Name)
- `Subject`
- `Marks`
- `ExamType`

## Academic Calendar screen

Use data source `AcademicCalendar` and fields:

- `Title`
- `EventDate`
- `Description`

## Holidays screen

Use data source `Holidays` and fields:

- `Title`
- `HolidayDate`
- `Notes`

## Fee Structure screen

Use data source `FeeStructure` and fields:

- `Title`
- `TuitionFee`
- `ExamFee`
- `OtherFee`

## Fee Details screen

Use data source `FeeDetails` and fields:

- `Title`
- `ClassName`
- `TotalFee`
- `PaidFee`
- `BalanceFee`

Optional auto-balance while save:

```powerfx
Patch(
    FeeDetails,
    If(varEditMode, varCurrentRecord, Defaults(FeeDetails)),
    {
        Title: txtFdStudent.Text,
        ClassName: txtFdClass.Text,
        TotalFee: Value(txtFdTotal.Text),
        PaidFee: Value(txtFdPaid.Text),
        BalanceFee: Value(txtFdTotal.Text) - Value(txtFdPaid.Text)
    }
);
Refresh(FeeDetails);
```
