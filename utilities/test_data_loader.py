import os
import json
import yaml
from utilities.excel_utils import ExcelUtils
from config.config import TEST_DATA_DIR


class TestDataLoader:
    @staticmethod
    def load(filename: str, sheet: str = "Sheet1"):
        ext = os.path.splitext(filename)[1].lower()

        if ext == ".json":
            path = os.path.join(TEST_DATA_DIR, "json", filename)
            with open(path, encoding="utf-8") as f:
                return json.load(f)

        if ext in (".yml", ".yaml"):
            path = os.path.join(TEST_DATA_DIR, "yaml", filename)
            with open(path, encoding="utf-8") as f:
                return yaml.safe_load(f)

        if ext in (".xlsx", ".xls"):
            return ExcelUtils(filename, sheet).get_all_rows()

        raise ValueError(f"Unsupported test data format: '{ext}'")
