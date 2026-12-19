import os
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

os.environ["USE_AI"] = "False"
os.environ["SECRET_KEY"] = "test-secret"
os.environ["REMOTE_URL"] = "http://127.0.0.1:9"

import app as attendance_app


def test_demo_attendance_and_student_dashboard(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    attendance_app.init_db()
    attendance_app.create_admin()
    monkeypatch.setattr(attendance_app, "sync_remote_attendance", lambda *_args: None)

    client = attendance_app.app.test_client()

    signup = client.post(
        "/signup",
        data={"username": "Demo User", "password": "test-password"},
    )
    assert signup.status_code == 302

    login = client.post(
        "/login",
        data={"username": "Demo User", "password": "test-password"},
    )
    assert login.status_code == 302

    marked = client.post("/recognize_image", json={"subject": "AI"})
    assert marked.status_code == 200
    assert marked.get_json()["success"] is True

    summary = client.get("/student_dashboard")
    assert summary.status_code == 200
    payload = summary.get_json()
    assert payload["student"] == "Demo User"
    assert payload["percentage"] == 100
    assert payload["subjects"][0]["subject"] == "AI"

    # Marking again on the same day must not create a duplicate row.
    client.post("/recognize_image", json={"subject": "AI"})
    conn = sqlite3.connect("attendance.db")
    count = conn.execute(
        "SELECT COUNT(*) FROM attendance WHERE name=? AND subject=?",
        ("Demo User", "AI"),
    ).fetchone()[0]
    conn.close()
    assert count == 1
