# DAY 1 - STUDENT 2
# DOMAIN MODELS

# 1. STUDENT CLASS
class Student:
    def __init__(self, student_id, name, branch):
        self.student_id = student_id
        self.name = name
        self.branch = branch


# 2. ROOM CLASS
class Room:
    def __init__(self, room_id, capacity):
        self.room_id = room_id
        self.capacity = capacity
        self.occupied = 0

    def available_beds(self):
        return self.capacity - self.occupied


# 3. ALLOCATION CLASS
class Allocation:
    def __init__(self, allocation_id, student_id, room_id):
        self.allocation_id = allocation_id
        self.student_id = student_id
        self.room_id = room_id
        self.status = "Active"


# 4. COMPLAINT CLASS
class Complaint:
    def __init__(self, complaint_id, student_id, description):
        self.complaint_id = complaint_id
        self.student_id = student_id
        self.description = description
        self.status = "Pending"