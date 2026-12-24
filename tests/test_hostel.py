import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from repository import Repository
from services import HostelService

class HostelTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.repo = Repository(str(Path(self.temp.name) / "test.db"))
        self.service = HostelService(self.repo)
        self.service.add_student("S101", "Asha")
        self.service.add_student("S102", "Ravi")
        self.service.add_room("R101", 1)

    def tearDown(self):
        self.temp.cleanup()

    def test_allocate_room(self):
        self.service.allocate_room("S101", "R101")
        self.assertEqual(len(self.repo.list_allocations()), 1)

    def test_student_cannot_have_two_active_allocations(self):
        self.service.add_room("R102", 2)
        self.service.allocate_room("S101", "R101")
        with self.assertRaises(ValueError):
            self.service.allocate_room("S101", "R102")

    def test_full_room_rejects_second_student(self):
        self.service.allocate_room("S101", "R101")
        with self.assertRaises(ValueError):
            self.service.allocate_room("S102", "R101")

    def test_complaint_status(self):
        self.service.record_complaint("C101", "S101", "Light not working")
        self.service.update_complaint("C101", "resolved")
        self.assertEqual(self.repo.list_complaints()[0]["status"], "resolved")

if __name__ == "__main__":
    unittest.main()
