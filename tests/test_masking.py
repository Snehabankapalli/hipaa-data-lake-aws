"""Field-level examples with fabricated records only."""
import os
import unittest

os.environ.setdefault("PII_MASKING_SECRET", "synthetic-unit-test-only")
from src.masking.pii_masker import PatientRecordMasker


class MaskingTests(unittest.TestCase):
    def setUp(self):
        self.mask = PatientRecordMasker().mask

    def test_identifier_stays_joinable(self):
        a = self.mask({"patient_id": "sample-1"})
        self.assertNotEqual(a["patient_id"], "sample-1")
        self.assertEqual(a, self.mask({"patient_id": "sample-1"}))
        self.assertNotEqual(a, self.mask({"patient_id": "sample-2"}))

    def test_redaction_and_year(self):
        row = {"first_name": "Example", "admission_date": "2025-01-02"}
        self.assertEqual(self.mask(row), {"first_name": "[REDACTED]", "admission_date": "2025"})
        self.assertEqual(row["first_name"], "Example")

    def test_unknown_columns_pass_through(self):
        # This is why the demo is unsuitable for real patient records.
        self.assertEqual(self.mask({"notes": "sample"}), {"notes": "sample"})

    def test_invalid_date(self):
        self.assertEqual(self.mask({"date_of_birth": "invalid"})["date_of_birth"], "[DATE_REDACTED]")
