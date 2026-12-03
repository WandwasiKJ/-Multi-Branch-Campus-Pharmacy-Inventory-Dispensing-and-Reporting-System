import unittest
from unittest.mock import Mock, patch

from ui.app import PharmacyApp


class PendingPrescriptionTableStub:
    def selection(self):
        return ("prescription-row",)

    def item(self, _item, _option):
        return ("RX-UI-001", "PATIENT-001", "BR001", "PRESC-001", "pending")


class DispensingUiTests(unittest.TestCase):
    def test_dispensing_page_action_dispenses_and_refreshes_pending_list(self):
        app = PharmacyApp.__new__(PharmacyApp)
        app.pending_prescription_table = PendingPrescriptionTableStub()
        app.dispensing_service = Mock()
        app.refresh_prescriptions = Mock()
        app.refresh_pending_prescriptions = Mock()

        with patch("ui.app.messagebox.askyesno", return_value=True), patch(
            "ui.app.messagebox.showinfo"
        ):
            app.dispense_selected_prescription()

        app.dispensing_service.dispense.assert_called_once_with("RX-UI-001")
        app.refresh_pending_prescriptions.assert_called_once_with()
        app.refresh_prescriptions.assert_not_called()


if __name__ == "__main__":
    unittest.main()
