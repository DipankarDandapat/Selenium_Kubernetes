import os
import openpyxl
from config.config import TEST_DATA_DIR


class ExcelUtils:
    def __init__(self, filename: str, sheet: str = "Sheet1"):
        path = os.path.join(TEST_DATA_DIR, "excel", filename)
        self._wb = openpyxl.load_workbook(path)
        self._ws = self._wb[sheet]

    def get_row_count(self) -> int:
        return self._ws.max_row - 1  # exclude header

    def get_all_rows(self) -> list[dict]:
        headers = [cell.value for cell in self._ws[1]]
        rows = []
        for row in self._ws.iter_rows(min_row=2, values_only=True):
            rows.append(dict(zip(headers, row)))
        return rows

    def get_row(self, row_index: int) -> dict:
        """1-based row index (excluding header)."""
        headers = [cell.value for cell in self._ws[1]]
        row = list(self._ws.iter_rows(min_row=row_index + 1, max_row=row_index + 1, values_only=True))[0]
        return dict(zip(headers, row))
