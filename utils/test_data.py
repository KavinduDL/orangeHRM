import json
from pathlib import Path


def load_json(file_name: str):
    file_path = Path("data") / file_name

    with open(file_path, "r") as file:
        return json.load(file)