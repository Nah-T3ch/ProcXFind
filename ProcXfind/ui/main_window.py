"""Application shell and live local-system data collection."""

from datetime import datetime, timedelta
import platform
import socket
from time import time

import psutil
from PySide6.QtCore import QTimer, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QHBoxLayout,
    QMainWindow,
    QMessageBox,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

from ui.pages.activity import ActivityPage
from ui.pages.dashboard import DashboardPage
from ui.pages.processes import ProcessesPage
from ui.pages.search import SearchPage
from ui.pages.settings import SettingsPage
from ui.pages.startup import StartupPage
from ui.pages.storage import StoragePage
from ui.sidebar import Sidebar
from ui.titlebar import TitleBar
from ui.web_server import LocalDashboardServer


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("ProcXFind — System Intelligence")
        self.resize(1280, 820)
        self.setMinimumSize(980, 680)
        self._snapshot: dict = {}
        self.web_server = LocalDashboardServer(self._read_snapshot)
        root = QWidget()
        root.setObjectName("root")
        self.setCentralWidget(root)
        outer = QHBoxLayout(root)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        self.sidebar = Sidebar()
        outer.addWidget(self.sidebar)

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)
        outer.addWidget(content, 1)

        self.titlebar = TitleBar()
        self.titlebar.website_requested.connect(self.open_website)
        content_layout.addWidget(self.titlebar)

        self.pages = QStackedWidget()
        content_layout.addWidget(self.pages, 1)
        self.page_ids = {
            "dashboard": self._add_page(DashboardPage(self.refresh, self.navigate)),
            "processes": self._add_page(ProcessesPage(self.refresh)),
            "search": self._add_page(SearchPage()),
            "storage": self._add_page(StoragePage()),
            "startup": self._add_page(StartupPage()),
            "activity": self._add_page(ActivityPage()),
            "settings": self._add_page(SettingsPage()),
        }
        self.activity_page = self.pages.widget(self.page_ids["activity"])
        self.sidebar.navigate.connect(self.navigate)
        self.navigate("dashboard", log_event=False)
        self.refresh()

        self.timer = QTimer(self)
        self.timer.timeout.connect(lambda: self.refresh(log_event=False))
        self.timer.start(5000)

    def _add_page(self, page: QWidget) -> int:
        return self.pages.addWidget(page)

    def navigate(self, page_id: str, log_event: bool = True) -> None:
        if page_id not in self.page_ids:
            return
        self.pages.setCurrentIndex(self.page_ids[page_id])
        self.sidebar.set_active(page_id)
        self.titlebar.set_context(page_id.replace("_", " "))
        if log_event and hasattr(self, "activity_page"):
            self.activity_page.add_event(f"Opened {page_id.title()} page")

    def refresh(self, log_event: bool = True) -> None:
        self._snapshot = self._read_snapshot()
        processes = self._snapshot["processes"]
        cpu = self._snapshot["cpu_percent"]
        memory = self._snapshot["memory"]
        uptime = str(timedelta(seconds=self._snapshot["uptime_seconds"]))
        volumes = self._snapshot["volumes"]
        dashboard = self.pages.widget(self.page_ids["dashboard"])
        dashboard.set_snapshot(processes, cpu, memory["percent"], memory["used"], uptime)
        self.pages.widget(self.page_ids["processes"]).set_processes(processes)
        self.pages.widget(self.page_ids["search"]).set_processes(processes)
        self.pages.widget(self.page_ids["storage"]).set_volumes(volumes)
        self.titlebar.set_status(
            f"Updated {datetime.now().strftime('%H:%M:%S')}  ·  {len(processes)} processes"
        )
        if log_event and hasattr(self, "activity_page"):
            self.activity_page.add_event(f"Refreshed system snapshot ({len(processes)} processes)")

    @classmethod
    def _read_snapshot(cls) -> dict:
        processes = cls._read_processes()
        memory = psutil.virtual_memory()
        uptime_seconds = int(time() - psutil.boot_time())
        return {
            "updated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
            "hostname": socket.gethostname(),
            "platform": platform.platform(),
            "cpu_percent": round(psutil.cpu_percent(interval=None), 1),
            "memory": {
                "percent": round(memory.percent, 1),
                "used": memory.used,
                "total": memory.total,
            },
            "uptime_seconds": uptime_seconds,
            "process_count": len(processes),
            "processes": processes,
            "volumes": cls._read_volumes(),
        }

    def open_website(self) -> None:
        try:
            url = self.web_server.start()
        except (OSError, RuntimeError) as error:
            QMessageBox.critical(self, "Website version unavailable", str(error))
            return
        if not QDesktopServices.openUrl(QUrl(url)):
            QMessageBox.warning(
                self,
                "Could not open browser",
                f"The local dashboard is running at {url}, but Windows could not open a browser.",
            )
            return
        self.titlebar.set_status(f"Website open at {url.removeprefix('http://')}")

    def closeEvent(self, event) -> None:
        try:
            self.web_server.stop()
        except RuntimeError as error:
            QMessageBox.warning(self, "Dashboard server", str(error))
        super().closeEvent(event)

    @staticmethod
    def _read_processes() -> list[dict]:
        processes = []
        for item in psutil.process_iter(
            attrs=["pid", "name", "username", "memory_info", "cpu_percent", "status"]
        ):
            info = item.info
            memory = info.get("memory_info")
            processes.append({
                "pid": info.get("pid", 0),
                "name": info.get("name") or "Unknown process",
                "username": info.get("username") or "—",
                "memory": memory.rss if memory else 0,
                "cpu": info.get("cpu_percent") or 0.0,
                "status": info.get("status") or "—",
            })
        return sorted(processes, key=lambda process: process["cpu"], reverse=True)

    @staticmethod
    def _read_volumes() -> list[dict]:
        volumes = []
        for partition in psutil.disk_partitions(all=False):
            try:
                usage = psutil.disk_usage(partition.mountpoint)
            except (PermissionError, OSError, psutil.Error):
                continue
            volumes.append({
                "device": partition.device or partition.mountpoint,
                "mountpoint": partition.mountpoint,
                "used": usage.used,
                "total": usage.total,
            })
        return volumes