"""Unified, instant search across the current process snapshot."""

from PySide6.QtWidgets import QLabel, QVBoxLayout, QWidget

from ui.components import PageHeading, Panel, SearchField, SectionHeading, make_panel_layout, make_table
from ui.pages.common import populate_process_table
from ui.theme import COLORS


class SearchPage(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.processes: list[dict] = []
        root = QVBoxLayout(self)
        root.setContentsMargins(30, 27, 30, 26)
        root.setSpacing(20)
        root.addWidget(PageHeading("Search", "Find a running process by name, PID or account."))
        self.search = SearchField("Try “chrome”, a PID, or a username…")
        self.search.setMinimumHeight(48)
        self.search.textChanged.connect(self._render)
        root.addWidget(self.search)

        panel = Panel()
        panel_layout = make_panel_layout(panel, (17, 13, 17, 15))
        self.heading = SectionHeading("Matching processes", "Type to search")
        panel_layout.addWidget(self.heading)
        self.table = make_table(["PROCESS", "PID", "USER", "CPU", "MEMORY", "STATUS"])
        self.table.setMinimumHeight(430)
        panel_layout.addWidget(self.table)
        root.addWidget(panel, 1)
        self.hint = QLabel("Search updates instantly against the latest local process snapshot.")
        self.hint.setStyleSheet(f"color: {COLORS['muted']};")
        root.addWidget(self.hint)

    def set_processes(self, processes: list[dict]) -> None:
        self.processes = processes
        self._render()

    def _render(self) -> None:
        query = self.search.text().strip().casefold()
        matches = [
            process for process in self.processes
            if query and query in " ".join(
                str(process.get(key, "")) for key in ("name", "pid", "username")
            ).casefold()
        ]
        self.heading.title_label.setText(f"Matching processes  ·  {len(matches)}")
        populate_process_table(self.table, matches)