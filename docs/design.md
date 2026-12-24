# DAY 3 – USE CASES AND WORKFLOWS
## Student 2 – Hostel Room and Complaint Manager

### 1. Room Allocation – Valid Workflow

The valid workflow describes how a student successfully gets a hostel room.

Steps:
1. Start the application.
2. Enter the Student ID.
3. Check whether the student is registered.
4. Enter the Room ID.
5. Check whether the room exists.
6. Check room availability.
7. Check whether the student already has an active room allocation.
8. If all conditions are satisfied, allocate the room.
9. Increase the room occupancy by one.
10. Display "Room Allocated Successfully".

### 2. Room Allocation – Invalid Workflow

The invalid workflow describes situations where room allocation cannot be completed.

| No. | Invalid Condition | Expected System Response |
|---|---|---|
| 1 | Student ID does not exist | Student Not Found |
| 2 | Room ID does not exist | Room Not Found |
| 3 | Room is already full | Room Full |
| 4 | Student already has a room | Student Already Allocated |
| 5 | Invalid Student ID | Please Enter Valid Student ID |
| 6 | Room capacity is zero or negative | Invalid Room Capacity |

If any invalid condition occurs, the system must stop the allocation process and display an appropriate error message.

### 3. Complaint Registration – Valid Workflow

The valid workflow describes how a registered student successfully submits a complaint.

Steps:
1. Start the application.
2. Enter the Student ID.
3. Verify that the student is registered.
4. Enter the complaint description.
5. Generate a unique Complaint ID.
6. Set complaint status to "Pending".
7. Save the complaint.
8. Display "Complaint Registered Successfully".

### 4. Complaint Registration – Invalid Workflow

| No. | Invalid Condition | Expected System Response |
|---|---|---|
| 1 | Student ID does not exist | Student Not Found |
| 2 | Complaint description is empty | Please Enter Complaint |
| 3 | Duplicate Complaint ID | Complaint ID Already Exists |
| 4 | Invalid Complaint ID | Complaint Not Found |
| 5 | Complaint is already resolved | Complaint Already Resolved |
| 6 | Invalid complaint status | Invalid Status |

The system must validate the complaint details before saving or updating a complaint.

### 5. Complaint Status Management

Every complaint will have one of the following statuses:

1. Pending – Complaint has been registered but not resolved.
2. In Progress – Complaint is currently being handled.
3. Resolved – Complaint has been successfully resolved.

Only valid complaints can have their status updated.

### 6. Project Scope

#### In-Scope Features

1. Student registration.
2. Room management.
3. Room allocation.
4. Room release.
5. Room availability checking.
6. Complaint registration.
7. Complaint status tracking.
8. Complaint resolution.
9. Pending complaint reports.
10. Room occupancy reports.

#### Out-of-Scope Features

1. Online hostel fee payment.
2. Biometric attendance.
3. Online food ordering.
4. Automatic hostel gate access.
5. Parent notification system.

These features are excluded from the current version of the project.

### 7. Conclusion

The valid and invalid workflows help ensure that the Hostel Room and Complaint Manager operates correctly. Input validation prevents duplicate room allocations, room overcapacity and incorrect complaint entries. The defined project scope keeps the system focused on hostel room management and complaint resolution.