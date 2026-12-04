"""Unit tests for expert consultation queue."""

import unittest

from expert.consultations import ConsultationQueue


class TestConsultationQueue(unittest.TestCase):
    def test_submit_and_resolve_consultation(self) -> None:
        queue = ConsultationQueue()
        req_id = queue.submit_request("f1", "scan-99", "Yellow spots on rice")
        self.assertEqual(len(queue.list_pending()), 1)

        resolved = queue.resolve_request(req_id, "exp-1", "Apply copper fungicide")
        self.assertEqual(resolved["status"], "resolved")
        self.assertEqual(len(queue.list_pending()), 0)


if __name__ == "__main__":
    unittest.main()
