"""Focused smoke tests for the desktop UI."""

import os
import unittest

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PySide6.QtWidgets import QApplication, QProgressBar

from ui.main_window import MainWindow
from ui.pages.search import SearchPage
from ui.pages.storage import StoragePage


class UiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def test_process_search_filters_by_name_and_pid(self):
        page = SearchPage()
        page.set_processes([
            {"name": "chrome.exe", "pid": 42, "username": "alex", "cpu": 1.2, "memory": 0, "status": "running"},
            {"name": "python.exe", "pid": 99, "username": "alex", "cpu": 0.0, "memory": 0, "status": "sleeping"},
        ])

        page.search.setText("CHROME")
        self.assertEqual(page.table.rowCount(), 1)
        self.assertEqual(page.table.item(0, 0).text(), "chrome.exe")
        page.search.setText("99")
        self.assertEqual(page.table.rowCount(), 1)
        self.assertEqual(page.table.item(0, 0).text(), "python.exe")

    def test_storage_page_shows_usage_for_a_volume(self):
        page = StoragePage()
        page.set_volumes([
            {"device": "C:", "mountpoint": "C:\\", "used": 75, "total": 100},
        ])

        progress = page.findChild(QProgressBar)
        self.assertIsNotNone(progress)
        self.assertEqual(progress.value(), 75)

    def test_main_window_wires_all_navigation_pages(self):
        window = MainWindow()
        self.assertEqual(window.pages.count(), 7)
        self.assertEqual(window.titlebar.website_button.text(), "Website version")
        window.navigate("processes")
        self.assertEqual(window.pages.currentIndex(), window.page_ids["processes"])
        window.close()


if __name__ == "__main__":
    unittest.main()
