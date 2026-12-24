# DAY 2 - STUDENT 2
# BUSINESS RULES AND CALCULATIONS


# 1. CHECK ROOM AVAILABILITY
def check_room_availability(room):
    if room.occupied < room.capacity:
        return True
    return False


# 2. CALCULATE AVAILABLE BEDS
def calculate_available_beds(room):
    return room.capacity - room.occupied


# 3. CALCULATE OCCUPANCY PERCENTAGE
def calculate_occupancy(occupied, total_capacity):

    if total_capacity == 0:
        return 0

    return (occupied / total_capacity) * 100


# 4. CHECK DUPLICATE ALLOCATION
def check_duplicate_allocation(student_id, allocations):

    for allocation in allocations:
        if (allocation.student_id == student_id
                and allocation.status == "Active"):
            return True

    return False


# 5. CHECK COMPLAINT STATUS
def check_complaint_status(complaint):

    if complaint.status == "Pending":
        return "Complaint is Pending"

    elif complaint.status == "Resolved":
        return "Complaint is Resolved"

    return "Invalid Status"