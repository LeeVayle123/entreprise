import json
import os
from threading import Lock
from werkzeug.security import generate_password_hash

_lock = Lock()

DEFAULT_DATA = {
    "users": [
        {"id": 1, "username": "admin", "password": generate_password_hash("admin"), "role": "admin"},
        {"id": 2, "username": "employe", "password": generate_password_hash("employe"), "role": "employee"}
    ],
    "departments": [],
    "employees": [],
    "leave_requests": [],
    "meta": {"next_employee_id": 1, "next_leave_id": 1},
}


def _ensure_file(path: str) -> None:
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_DATA, f, indent=2, ensure_ascii=False)


def load_data(path: str) -> dict:
    _ensure_file(path)
    with _lock:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)


def save_data(path: str, data: dict) -> None:
    with _lock:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)


def get_department_name(data: dict, dept_id: int) -> str:
    for dept in data["departments"]:
        if dept["id"] == dept_id:
            return dept["name"]
    return "—"


def get_employee(data: dict, emp_id: int) -> dict | None:
    return next((e for e in data["employees"] if e["id"] == emp_id), None)


def get_user_by_username(data: dict, username: str) -> dict | None:
    return next((u for u in data.get("users", []) if u["username"] == username), None)


def get_user_by_id(data: dict, user_id: int) -> dict | None:
    return next((u for u in data.get("users", []) if u["id"] == user_id), None)
