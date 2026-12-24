# DAY 3 - STUDENT 2
# UNIT TESTING FOR BUSINESS LOGIC

import unittest

from src.models import Student, Room, Allocation, Complaint

from src.services import (
    check_room_availability,
    calculate_available_beds,
    calculate_occupancy,
    check_duplicate_allocation,
    check_complaint_status
)


class TestHostelServices(unittest.TestCase):

    # TEST 1: Check room availability
    def test_room_available(self):
        room = Room(101, 4)
        room.occupied = 2

        self.assertTrue(check_room_availability(room))

    # TEST 2: Check full room
    def test_room_full(self):
        room = Room(102, 2)
        room.occupied = 2

        self.assertFalse(check_room_availability(room))

    # TEST 3: Calculate available beds
    def test_available_beds(self):
        room = Room(103, 4)
        room.occupied = 2

        self.assertEqual(calculate_available_beds(room), 2)

    # TEST 4: Calculate occupancy percentage
    def test_occupancy_percentage(self):
        result = calculate_occupancy(15, 20)

        self.assertEqual(result, 75)

    # TEST 5: Check zero room capacity
    def test_zero_capacity(self):
        result = calculate_occupancy(0, 0)

        self.assertEqual(result, 0)

    # TEST 6: Check duplicate allocation
    def test_duplicate_allocation(self):
        allocation = Allocation(1, 101, 201)

        allocations = [allocation]

        result = check_duplicate_allocation(101, allocations)

        self.assertTrue(result)

    # TEST 7: Check different student allocation
    def test_no_duplicate_allocation(self):
        allocation = Allocation(1, 101, 201)

        allocations = [allocation]

        result = check_duplicate_allocation(102, allocations)

        self.assertFalse(result)

    # TEST 8: Check pending complaint
    def test_pending_complaint(self):
        complaint = Complaint(1, 101, "Water problem")

        result = check_complaint_status(complaint)

        self.assertEqual(result, "Complaint is Pending")

    # TEST 9: Check resolved complaint
    def test_resolved_complaint(self):
        complaint = Complaint(2, 101, "Fan not working")
        complaint.status = "Resolved"

        result = check_complaint_status(complaint)

        self.assertEqual(result, "Complaint is Resolved")

    # TEST 10: Check invalid complaint status
    def test_invalid_complaint_status(self):
        complaint = Complaint(3, 101, "Cleaning problem")
        complaint.status = "Invalid"

        result = check_complaint_status(complaint)

        self.assertEqual(result, "Invalid Status")


if __name__ == "__main__":
    unittest.main()