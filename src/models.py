from dataclasses import dataclass

@dataclass
class Student:
    student_id: str
    name: str
    phone: str = ""

@dataclass
class Room:
    room_id: str
    capacity: int

@dataclass
class Allocation:
    allocation_id: int
    student_id: str
    room_id: str
    active: bool

@dataclass
class Complaint:
    complaint_id: str
    student_id: str
    description: str
    status: str = "open"
