class HostelService:
    VALID_STATUSES = {"open", "in progress", "resolved"}

    def __init__(self, repository):
        self.repo = repository

    @staticmethod
    def required(value, field):
        value = value.strip()
        if not value:
            raise ValueError(f"{field} cannot be blank.")
        return value

    def add_student(self, student_id, name, phone=""):
        student_id = self.required(student_id, "Student ID")
        name = self.required(name, "Name")
        self.repo.add_student(student_id, name, phone.strip())

    def add_room(self, room_id, capacity):
        room_id = self.required(room_id, "Room ID")
        try:
            capacity = int(capacity)
        except (TypeError, ValueError):
            raise ValueError("Capacity must be a whole number.")
        if capacity <= 0:
            raise ValueError("Capacity must be greater than zero.")
        self.repo.add_room(room_id, capacity)

    def allocate_room(self, student_id, room_id):
        student_id = self.required(student_id, "Student ID")
        room_id = self.required(room_id, "Room ID")
        if not self.repo.get_student(student_id):
            raise ValueError("Student not found.")
        room = self.repo.get_room(room_id)
        if not room:
            raise ValueError("Room not found.")
        if self.repo.active_allocation(student_id):
            raise ValueError("Student already has an active room allocation.")
        if self.repo.room_occupancy(room_id) >= room["capacity"]:
            raise ValueError("Room is full.")
        self.repo.allocate(student_id, room_id)

    def release_room(self, student_id):
        student_id = self.required(student_id, "Student ID")
        if not self.repo.release(student_id):
            raise ValueError("No active allocation found for this student.")

    def record_complaint(self, complaint_id, student_id, description):
        complaint_id = self.required(complaint_id, "Complaint ID")
        student_id = self.required(student_id, "Student ID")
        description = self.required(description, "Description")
        if not self.repo.get_student(student_id):
            raise ValueError("Student not found.")
        self.repo.add_complaint(complaint_id, student_id, description)

    def update_complaint(self, complaint_id, status):
        complaint_id = self.required(complaint_id, "Complaint ID")
        status = self.required(status, "Status").lower()
        if status not in self.VALID_STATUSES:
            raise ValueError("Status must be: open, in progress, or resolved.")
        if not self.repo.update_complaint(complaint_id, status):
            raise ValueError("Complaint not found.")
