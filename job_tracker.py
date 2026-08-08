import sqlite3
from datetime import datetime

DB_NAME = "applications.db"

def connect():
    return sqlite3.connect(DB_NAME)

def create_table():
    with connect() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company TEXT NOT NULL,
                position TEXT NOT NULL,
                date_applied TEXT NOT NULL,
                status TEXT NOT NULL,
                notes TEXT
            )
        """)

def add_application():
    company = input("Company: ").strip()
    position = input("Position: ").strip()
    status = input("Status (Applied/Interview/Rejected/Offer): ").strip()
    notes = input("Notes: ").strip()
    if not company or not position:
        print("Company and position are required.")
        return
    date_applied = datetime.now().strftime("%Y-%m-%d")
    with connect() as conn:
        conn.execute(
            """INSERT INTO applications
            (company, position, date_applied, status, notes)
            VALUES (?, ?, ?, ?, ?)""",
            (company, position, date_applied, status, notes))
    print("Application added successfully.")

def view_applications():
    with connect() as conn:
        rows = conn.execute(
            """SELECT id, company, position, date_applied, status, notes
            FROM applications ORDER BY id DESC"""
        ).fetchall()
    if not rows:
        print("No applications found.")
        return
    print("\nID | Company | Position | Date | Status | Notes")
    print("-" * 90)
    for row in rows:
        print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]}")

def search_applications():
    term = input("Search company or position: ").strip()
    with connect() as conn:
        rows = conn.execute(
            """SELECT id, company, position, date_applied, status, notes
            FROM applications
            WHERE company LIKE ? OR position LIKE ?
            ORDER BY id DESC""",
            (f"%{term}%", f"%{term}%")).fetchall()
    if not rows:
        print("No matching applications found.")
        return
    for row in rows:
        print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]}")

def update_status():
    try:
        application_id = int(input("Application ID: "))
    except ValueError:
        print("Invalid ID.")
        return
    new_status = input("New status (Applied/Interview/Rejected/Offer): ").strip()
    with connect() as conn:
        cursor = conn.execute(
            "UPDATE applications SET status = ? WHERE id = ?",
            (new_status, application_id))
    print("Application status updated." if cursor.rowcount else "Application not found.")

def delete_application():
    try:
        application_id = int(input("Application ID to delete: "))
    except ValueError:
        print("Invalid ID.")
        return
    with connect() as conn:
        cursor = conn.execute(
            "DELETE FROM applications WHERE id = ?", (application_id,))
    print("Application deleted." if cursor.rowcount else "Application not found.")

def status_summary():
    with connect() as conn:
        rows = conn.execute(
            """SELECT status, COUNT(*) FROM applications
            GROUP BY status ORDER BY COUNT(*) DESC"""
        ).fetchall()
    if not rows:
        print("No applications found.")
        return
    print("\nAPPLICATION SUMMARY")
    print("-" * 25)
    for status, count in rows:
        print(f"{status}: {count}")

def main():
    create_table()
    while True:
        print("""
===== JOB APPLICATION TRACKER =====
1. Add application
2. View applications
3. Search applications
4. Update application status
5. Delete application
6. Application status summary
7. Exit
""")
        choice = input("Choose an option: ").strip()
        if choice == "1": add_application()
        elif choice == "2": view_applications()
        elif choice == "3": search_applications()
        elif choice == "4": update_status()
        elif choice == "5": delete_application()
        elif choice == "6": status_summary()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
