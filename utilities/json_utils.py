import json
import os
from config.config import TEST_DATA_DIR


class JsonUtils:
    @staticmethod
    def load(filename: str) -> dict | list:
        path = os.path.join(TEST_DATA_DIR, "json", filename)
        with open(path, encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def write(filename: str, data: dict | list) -> None:
        path = os.path.join(TEST_DATA_DIR, "json", filename)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
