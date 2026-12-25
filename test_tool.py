import json
import unittest
from tool import analyze
def event(time, user="demo", outcome="failure"):
    return json.dumps({"timestamp":time,"user":user,"outcome":outcome})
class TestLogs(unittest.TestCase):
    def test_threshold_and_windows(self):
        r=analyze([event("2026-01-01T10:00:00Z"),event("2026-01-01T10:01:00Z"),event("2026-01-01T10:16:00Z")],2)
        self.assertEqual(len(r["alerts"]),1); self.assertEqual(r["alerts"][0]["failed_attempts"],2)
    def test_malformed_and_success(self):
        r=analyze(["bad",event("2026-01-01T01:00:00Z",outcome="success")])
        self.assertEqual(r["malformed_records"],1); self.assertEqual(r["outcomes"],{"success":1})
    def test_invalid_window(self):
        with self.assertRaises(ValueError): analyze([],0)
if __name__=="__main__": unittest.main()
