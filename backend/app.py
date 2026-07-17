import os
from pathlib import Path

from flask import Flask, jsonify, request, send_file, send_from_directory
from openpyxl import Workbook, load_workbook

app = Flask(__name__)

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

DEFAULT_EXCEL_FILE = Path(__file__).resolve().parent / "data" / "school_data.xlsx"
EXTERNAL_EXCEL_FILE = Path(r"C:\Users\anjal\Downloads\School-Data.xlsx")
EXCEL_FILE = Path(os.environ.get("SCHOOL_EXCEL_FILE", str(EXTERNAL_EXCEL_FILE if EXTERNAL_EXCEL_FILE.exists() else DEFAULT_EXCEL_FILE))).resolve()
DATA_DIR = EXCEL_FILE.parent

RESOURCES = {
    "students": {
        "sheet": "Students-Details",
        "fields": ["name", "standard_class"],
        "defaults": [
            {"id": 1, "name": "Test1", "standard_class": "PREKG"},
            {"id": 2, "name": "Test2", "standard_class": "KG1"},
        ],
    },
    "marks": {
        "sheet": "Student-Marks",
        "fields": ["student_name", "english", "maths", "telugu", "total_marks", "test_details"],
        "defaults": [
            {"id": 1, "student_name": "test1", "english": "10", "maths": "5", "telugu": "2", "total_marks": "1", "test_details": "Test1"},
        ],
    },
    "academic-calendar": {
        "sheet": "Academic-Calendar",
        "fields": ["event_name", "event_date", "description"],
        "defaults": [
            {"id": 1, "event_name": "School Reopens", "event_date": "2026-06-10", "description": "New academic year starts"},
        ],
    },
    "holidays": {
        "sheet": "Holiday-List",
        "fields": ["holiday_name", "holiday_date"],
        "defaults": [
            {"id": 1, "holiday_name": "Independence Day", "holiday_date": "2026-08-15"},
        ],
    },
    "fee-structure": {
        "sheet": "Fee-Structure",
        "fields": ["class_name", "tuition_fee", "kit_fee"],
        "defaults": [
            {"id": 1, "class_name": "PREKG", "tuition_fee": "0", "kit_fee": "0"},
        ],
    },
    "fee-details": {
        "sheet": "Fee-Details",
        "fields": ["student_name", "class_name", "total_fee", "paid_fee", "balance_fee"],
        "defaults": [
            {"id": 1, "student_name": "Test1", "class_name": "KG1", "total_fee": "28000", "paid_fee": "21000", "balance_fee": "7000"},
        ],
    },
}


def _get_cell_value(row: tuple, index: int) -> str:
    if index < len(row):
        return str(row[index] or "").strip()
    return ""


def _calculate_student_summary(item: dict) -> dict:
    mark_fields = ["english_marks", "mathematics_marks", "science_marks", "social_science_marks", "hindi_marks"]
    values: list[float] = []

    for field in mark_fields:
        raw_value = item.get(field, "")
        if raw_value in (None, ""):
            continue
        try:
            values.append(float(raw_value))
        except (TypeError, ValueError):
            continue

    if not values:
        return {"total_marks": "0", "percentage": "0.0", "grade": "D"}

    total_marks = sum(values)
    percentage = round((total_marks / (len(values) * 100)) * 100, 1)
    if len(values) >= 5:
        if percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 50:
            grade = "C"
        else:
            grade = "D"
    else:
        if percentage >= 80:
            grade = "A"
        elif percentage >= 60:
            grade = "C"
        else:
            grade = "D"

    total_value = str(int(total_marks)) if total_marks.is_integer() else str(total_marks)
    return {"total_marks": total_value, "percentage": f"{percentage:.1f}", "grade": grade}


def _rows_from_items(resource_key: str, items: list[dict]) -> list[list]:
    fields = ["id", *RESOURCES[resource_key]["fields"]]
    return [[item.get(field, "") for field in fields] for item in items]


def _create_excel_with_defaults() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    workbook = Workbook()
    first = True
    for resource_key, config in RESOURCES.items():
        if first:
            sheet = workbook.active
            sheet.title = config["sheet"]
            first = False
        else:
            sheet = workbook.create_sheet(config["sheet"])

        sheet.append(["id", *config["fields"]])
        for row in _rows_from_items(resource_key, config["defaults"]):
            sheet.append(row)
    workbook.save(EXCEL_FILE)
    workbook.close()


def _load_all_from_excel() -> dict[str, list[dict]]:
    if not EXCEL_FILE.exists():
        _create_excel_with_defaults()

    workbook = load_workbook(EXCEL_FILE)
    data_store: dict[str, list[dict]] = {}

    for resource_key, config in RESOURCES.items():
        sheet = workbook[config["sheet"]] if config["sheet"] in workbook.sheetnames else workbook.create_sheet(config["sheet"])
        expected_fields = ["id", *config["fields"]]
        loaded_rows: list[dict] = []

        for row_index, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
            if not row or row[0] is None:
                continue
            try:
                item_id = int(row[0])
            except (TypeError, ValueError):
                item_id = row_index - 1
            row_data = {"id": item_id}
            for index, field_name in enumerate(config["fields"], start=1):
                row_data[field_name] = _get_cell_value(row, index)
            loaded_rows.append(row_data)

        if not loaded_rows:
            loaded_rows = [item.copy() for item in config["defaults"]]
            sheet.delete_rows(1, sheet.max_row)
            sheet.append(expected_fields)
            for row in _rows_from_items(resource_key, loaded_rows):
                sheet.append(row)

        data_store[resource_key] = loaded_rows

    workbook.save(EXCEL_FILE)
    workbook.close()
    return data_store


def _save_resource_to_excel(resource_key: str) -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not EXCEL_FILE.exists():
        _create_excel_with_defaults()

    workbook = load_workbook(EXCEL_FILE)
    config = RESOURCES[resource_key]

    if config["sheet"] in workbook.sheetnames:
        sheet = workbook[config["sheet"]]
        sheet.delete_rows(1, sheet.max_row)
    else:
        sheet = workbook.create_sheet(config["sheet"])

    sheet.append(["id", *config["fields"]])
    for row in _rows_from_items(resource_key, DATA[resource_key]):
        sheet.append(row)

    workbook.save(EXCEL_FILE)
    workbook.close()


def _next_id(resource_key: str) -> int:
    rows = DATA[resource_key]
    return (max(item["id"] for item in rows) + 1) if rows else 1


def _resource_exists(resource_key: str) -> bool:
    return resource_key in RESOURCES


def _refresh_data_from_excel() -> None:
    global DATA
    DATA = _load_all_from_excel()


DATA = _load_all_from_excel()


def _save_or_rollback(resource_key: str, snapshot: list[dict]):
    try:
        _save_resource_to_excel(resource_key)
        return None
    except PermissionError:
        DATA[resource_key] = snapshot
        return jsonify({"error": "Excel file is open. Close 'school_data.xlsx' in Excel and try again."}), 423
    except Exception:
        DATA[resource_key] = snapshot
        return jsonify({"error": "Failed to save data to Excel."}), 500


@app.get("/")
def serve_index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.get("/api/health")
def health_check():
    return jsonify({"status": "ok", "message": "School API is running"})


@app.get("/api/<resource_key>")
def get_items(resource_key: str):
    _refresh_data_from_excel()
    if not _resource_exists(resource_key):
        return jsonify({"error": "resource not found"}), 404
    return jsonify(DATA[resource_key])


@app.post("/api/<resource_key>")
def add_item(resource_key: str):
    _refresh_data_from_excel()
    if not _resource_exists(resource_key):
        return jsonify({"error": "resource not found"}), 404

    config = RESOURCES[resource_key]
    payload = request.get_json(silent=True) or {}
    item = {"id": _next_id(resource_key)}

    for field in config["fields"]:
        value = str(payload.get(field, "")).strip()
        if not value:
            return jsonify({"error": f"{field} is required"}), 400
        item[field] = value

    snapshot = [row.copy() for row in DATA[resource_key]]
    DATA[resource_key].append(item)
    rollback_response = _save_or_rollback(resource_key, snapshot)
    if rollback_response:
        return rollback_response
    return jsonify(item), 201


@app.put("/api/<resource_key>/<int:item_id>")
def update_item(resource_key: str, item_id: int):
    _refresh_data_from_excel()
    if not _resource_exists(resource_key):
        return jsonify({"error": "resource not found"}), 404

    config = RESOURCES[resource_key]
    payload = request.get_json(silent=True) or {}

    for item in DATA[resource_key]:
        if item["id"] == item_id:
            snapshot = [row.copy() for row in DATA[resource_key]]
            for field in config["fields"]:
                if field in payload:
                    new_value = str(payload.get(field, "")).strip()
                    if new_value:
                        item[field] = new_value
            rollback_response = _save_or_rollback(resource_key, snapshot)
            if rollback_response:
                return rollback_response
            return jsonify(item)
    return jsonify({"error": "item not found"}), 404


@app.delete("/api/<resource_key>/<int:item_id>")
def delete_item(resource_key: str, item_id: int):
    _refresh_data_from_excel()
    if not _resource_exists(resource_key):
        return jsonify({"error": "resource not found"}), 404

    for index, item in enumerate(DATA[resource_key]):
        if item["id"] == item_id:
            snapshot = [row.copy() for row in DATA[resource_key]]
            DATA[resource_key].pop(index)
            rollback_response = _save_or_rollback(resource_key, snapshot)
            if rollback_response:
                return rollback_response
            return "", 204
    return jsonify({"error": "item not found"}), 404


@app.get("/api/export")
def export_excel():
    if not EXCEL_FILE.exists():
        _create_excel_with_defaults()
    response = send_file(
        EXCEL_FILE,
        as_attachment=True,
        download_name="school_data.xlsx",
        conditional=False,
    )
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
