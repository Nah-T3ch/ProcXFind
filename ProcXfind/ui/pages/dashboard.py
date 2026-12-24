"""At-a-glance system overview."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QHBoxLayout, QLabel, QVBoxLayout, QWidget

from ui.components import MetricCard, PageHeading, Panel, SectionHeading, make_action_button, make_panel_layout, make_table
from ui.pages.common import populate_process_table
from ui.theme import COLORS


class DashboardPage(QWidget):
    def __init__(self, refresh_callback, navigate_callback, parent: QWidget | None = None):
        super().__init__(parent)
        root = QVBoxLayout(self)
        root.setContentsMargins(30, 27, 30, 26)
        root.setSpacing(19)

        refresh = make_action_button("Refresh", primary=True)
        refresh.clicked.connect(lambda checked=False: refresh_callback())
        root.addWidget(PageHeading("Good to have you back.", "Your system at a glance.", refresh))

        metrics = QHBoxLayout()
        metrics.setSpacing(12)
        self.process_metric = MetricCard("Processes", "—", "Detected on this device", COLORS["accent"])
        self.cpu_metric = MetricCard("CPU usage", "—", "Current system load", COLORS["green"])
        self.memory_metric = MetricCard("Memory", "—", "In use right now", COLORS["amber"])
        self.uptime_metric = MetricCard("System uptime", "—", "Since last restart")
        for card in (self.process_metric, self.cpu_metric, self.memory_metric, self.uptime_metric):
            metrics.addWidget(card, 1)
        root.addLayout(metrics)

        insight = Panel()
        insight_layout = QHBoxLayout(insight)
        insight_layout.setContentsMargins(18, 14, 18, 14)
        insight_layout.setSpacing(15)
        glow = QLabel("i")
        glow.setStyleSheet(f"color: {COLORS['accent']}; font-size: 19pt;")
        title_copy = QVBoxLayout()
        title_copy.setSpacing(3)
        title = QLabel("Local system snapshot")
        title.setStyleSheet("font-weight: 650;")
        self.snapshot_label = QLabel("Ready to inspect processes and resource usage.")
        self.snapshot_label.setStyleSheet(f"color: {COLORS['muted']};")
        title_copy.addWidget(title)
        title_copy.addWidget(self.snapshot_label)
        insight_layout.addWidget(glow)
        insight_layout.addLayout(title_copy, 1)
        insight_layout.addWidget(QLabel("LIVE  ●"))
        insight_layout.itemAt(2).widget().setStyleSheet(
            f"color: {COLORS['green']}; font-size: 8pt; font-weight: 700;"
        )
        root.addWidget(insight)

        panel = Panel()
        table_layout = make_panel_layout(panel, (17, 13, 17, 14))
        header = QHBoxLayout()
        header.addWidget(SectionHeading("Most active processes", "Sorted by CPU usage"))
        header.addStretch()
        view_all = make_action_button("View all  →")
        view_all.clicked.connect(lambda: navigate_callback("processes"))
        header.addWidget(view_all)
        table_layout.addLayout(header)
        self.table = make_table(["PROCESS", "PID", "USER", "CPU", "MEMORY", "STATUS"])
        self.table.setMinimumHeight(240)
        table_layout.addWidget(self.table)
        root.addWidget(panel, 1)

    def set_snapshot(self, processes: list[dict], cpu: float, memory_percent: float, memory_used: int, uptime: str) -> None:
        self.process_metric.set_value(str(len(processes)))
        self.cpu_metric.set_value(f"{cpu:.0f}%", f"{cpu:.1f}% total CPU")
        self.memory_metric.set_value(f"{memory_percent:.0f}%", f"{_format_gb(memory_used)} in use")
        self.uptime_metric.set_value(uptime)
        self.snapshot_label.setText(
            f"{len(processes)} processes found · CPU at {cpu:.1f}% · memory at {memory_percent:.1f}%."
        )
        populate_process_table(self.table, processes[:6])


def _format_gb(value: int) -> str:
    return f"{value / (1024 ** 3):.1f} GB"