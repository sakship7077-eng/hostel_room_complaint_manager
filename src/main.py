from repository import Repository
from services import HostelService

def show_rows(rows):
    if not rows:
        print("No records found.")
        return
    for row in rows:
        print(" | ".join(f"{key}: {row[key]}" for key in row.keys()))

def main():
    repo = Repository()
    service = HostelService(repo)

    while True:
        print("""
===== HOSTEL ROOM AND COMPLAINT MANAGER =====
1. Add student
2. Add room
3. Allocate room
4. Release room
5. View active allocations
6. Register complaint
7. Update complaint status
8. View complaints
9. Room vacancy report
0. Exit
""")
        choice = input("Enter choice: ").strip()
        try:
            if choice == "1":
                sid = input("Student ID: ")
                name = input("Student name: ")
                phone = input("Phone (optional): ")
                service.add_student(sid, name, phone)
                print("Student registered successfully.")
            elif choice == "2":
                rid = input("Room ID: ")
                capacity = input("Room capacity: ")
                service.add_room(rid, capacity)
                print("Room registered successfully.")
            elif choice == "3":
                sid = input("Student ID: ")
                rid = input("Room ID: ")
                service.allocate_room(sid, rid)
                print(f"{sid} allocated to {rid}.")
            elif choice == "4":
                sid = input("Student ID: ")
                service.release_room(sid)
                print("Room allocation released.")
            elif choice == "5":
                show_rows(repo.list_allocations())
            elif choice == "6":
                cid = input("Complaint ID: ")
                sid = input("Student ID: ")
                desc = input("Complaint description: ")
                service.record_complaint(cid, sid, desc)
                print(f"Complaint {cid}: open")
            elif choice == "7":
                cid = input("Complaint ID: ")
                status = input("New status (open/in progress/resolved): ")
                service.update_complaint(cid, status)
                print("Complaint status updated.")
            elif choice == "8":
                show_rows(repo.list_complaints())
            elif choice == "9":
                show_rows(repo.vacancy_report())
            elif choice == "0":
                print("Thank you. Goodbye!")
                break
            else:
                print("Invalid menu choice.")
        except ValueError as exc:
            print("Error:", exc)
        except Exception as exc:
            # SQLite constraint errors (e.g. duplicate IDs) are shown clearly.
            print("Operation failed:", exc)

if __name__ == "__main__":
    main()
