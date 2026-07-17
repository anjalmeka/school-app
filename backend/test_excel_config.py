import os
import unittest

import app


class ExcelConfigTests(unittest.TestCase):
    def test_uses_downloaded_workbook_when_available(self):
        if os.path.exists(r"C:\Users\anjal\Downloads\School-Data.xlsx"):
            self.assertEqual(str(app.EXCEL_FILE), r"C:\Users\anjal\Downloads\School-Data.xlsx")


if __name__ == "__main__":
    unittest.main()
