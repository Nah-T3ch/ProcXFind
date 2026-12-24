"""Live process explorer page."""

from PySide6.QtWidgets import QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ui.components import PageHeading, Panel, SearchField, SectionHeading, make_action_button, make_panel_layout, make_table
from ui.pages.common import populate_process_table
from ui.theme import COLORS


class ProcessesPage(QWidget):
    def __init__(self, refresh_callback, parent: QWidget | None = None):
        super().__init__(parent)
        self.processes: list[dict] = []
        root = QVBoxLayout(self)
        root.setContentsMargins(30, 27, 30, 26)
        root.setSpacing(20)

        refresh = make_action_button("Refresh", primary=True)
        refresh.clicked.connect(lambda checked=False: refresh_callback())
        root.addWidget(PageHeading("Processes", "A clear view of what’s running on your device.", refresh))

        toolbar = QHBoxLayout()
        self.search = SearchField("Filter by process name, PID or user…")
        self.search.textChanged.connect(self._render)
        self.count = QLabel("0 processes")
        self.count.setStyleSheet(f"color: {COLORS['muted']};")
        toolbar.addWidget(self.search, 1)
        toolbar.addWidget(self.count)
        root.addLayout(toolbar)

        panel = Panel()
        panel_layout = make_panel_layout(panel, (17, 13, 17, 15))
        panel_layout.addWidget(SectionHeading("Running processes", "Live system snapshot"))
        self.table = make_table(["PROCESS", "PID", "USER", "CPU", "MEMORY", "STATUS"])
        self.table.setMinimumHeight(430)
        panel_layout.addWidget(self.table)
        root.addWidget(panel, 1)

    def set_processes(self, processes: list[dict]) -> None:
        self.processes = processes
        self._render()

    def _render(self) -> None:
        query = self.search.text().strip().casefold()
        visible = [
            process for process in self.processes
            if not query or query in " ".join(
                str(process.get(key, "")) for key in ("name", "pid", "username")
            ).casefold()
        ]
        self.count.setText(f"{len(visible)} processes")
        populate_process_table(self.table, visible)