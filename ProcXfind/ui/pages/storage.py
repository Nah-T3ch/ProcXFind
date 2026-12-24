"""Disk usage overview."""

from PySide6.QtWidgets import QGridLayout, QLabel, QProgressBar, QVBoxLayout, QWidget

from ui.components import PageHeading, Panel, SectionHeading, make_panel_layout
from ui.pages.common import format_bytes
from ui.theme import COLORS


class StoragePage(QWidget):
    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.volumes: list[dict] = []
        self._rendered = False
        root = QVBoxLayout(self)
        root.setContentsMargins(30, 27, 30, 26)
        root.setSpacing(20)
        root.addWidget(PageHeading("Storage", "Space usage across mounted local volumes."))
        self.grid = QGridLayout()
        self.grid.setSpacing(14)
        root.addLayout(self.grid)
        root.addStretch()

    def set_volumes(self, volumes: list[dict]) -> None:
        if self._rendered and volumes == self.volumes:
            return
        self._rendered = True
        self.volumes = volumes
        while self.grid.count():
            item = self.grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()
        if not volumes:
            empty = QLabel("No accessible mounted volumes were found.")
            empty.setStyleSheet(f"color: {COLORS['muted']}; padding: 22px;")
            self.grid.addWidget(empty, 0, 0)
            return
        for index, volume in enumerate(volumes):
            card = Panel()
            layout = make_panel_layout(card)
            layout.addWidget(SectionHeading(volume["mountpoint"], volume["device"]))
            used = volume["used"]
            total = volume["total"]
            percentage = used / total * 100 if total else 0
            summary = QLabel(f"{format_bytes(used)} used  ·  {format_bytes(total - used)} free")
            summary.setStyleSheet(f"color: {COLORS['muted']};")
            bar = QProgressBar()
            bar.setRange(0, 100)
            bar.setValue(round(percentage))
            bar.setTextVisible(False)
            bar.setFixedHeight(7)
            bar.setStyleSheet(
                f"QProgressBar {{ background: {COLORS['surface_raised']}; border: 0; "
                "border-radius: 3px; }"
                f"QProgressBar::chunk {{ background: {COLORS['accent']}; border-radius: 3px; }}"
            )
            pct = QLabel(f"{percentage:.0f}% used")
            pct.setStyleSheet("font-size: 17pt; font-weight: 700;")
            layout.addWidget(summary)
            layout.addWidget(bar)
            layout.addWidget(pct)
            self.grid.addWidget(card, index // 2, index % 2)