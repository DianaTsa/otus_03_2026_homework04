import json
from typing import List, Dict, Any

def load_users(json_file: str) -> List[Dict[str, Any]]:
    with open(json_file, "r", encoding="utf-8") as f:
        users = json.load(f)
    return users
