# Hostel Room and Complaint Manager

A Python command-line application with SQLite storage. It uses fictional student data.

## Requirements
- Python 3.9 or newer
- No third-party Python packages are required

## Run on Windows PowerShell
```powershell
cd hostel_room_complaint_manager
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONPATH = "src"
python src/main.py
```

If PowerShell blocks virtual-environment activation, run without activating:
```powershell
$env:PYTHONPATH = "src"
python src/main.py
```

## Run tests
```powershell
python -m unittest discover -s tests -v
```

## Features
1. Register students and rooms
2. Allocate and release rooms
3. Prevent a student from holding more than one active allocation
4. Prevent room capacity from being exceeded
5. Register complaints and update their status
6. View allocations, complaints and room vacancy report

## Sample data to enter
- Add student: S101, Asha Patil
- Add room: R101, capacity 2
- Allocate: S101 to R101
- Complaint: C101, S101, Light not working

The database is created automatically at `data/hostel.db`.

## Project structure
```text
hostel_room_complaint_manager/
├── src/
│   ├── main.py
│   ├── models.py
│   ├── services.py
│   └── repository.py
├── tests/
│   └── test_hostel.py
├── data/
└── README.md
```
