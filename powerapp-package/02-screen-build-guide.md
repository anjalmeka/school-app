# Screen Build Guide

Create a Canvas App and add these screens:

1. `HomeScreen`
2. `StudentsScreen`
3. `MarksScreen`
4. `CalendarScreen`
5. `HolidaysScreen`
6. `FeeStructureScreen`
7. `FeeDetailsScreen`

## Shared layout per data screen

For each module screen:

- Header label (page title)
- Search input (`txtSearch...`)
- New/Edit form (Edit Form control)
- Save button
- Clear button
- Data gallery/table
- Edit + Delete icons in each row
- Refresh button

## Home screen

Add cards showing record counts:

- Total Students
- Total Marks Records
- Total Calendar Events
- Total Holidays
- Fee Structure Rows
- Fee Details Rows

## Navigation

Left menu buttons:

- Home
- Students
- Marks
- Calendar
- Holidays
- Fee Structure
- Fee Details

Each button `OnSelect`:

`Navigate(ScreenName, ScreenTransition.Fade)`
