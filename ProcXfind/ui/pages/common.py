"""Shared process table helpers."""

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem

from ui.theme import COLORS


def populate_process_table(table: QTableWidget, processes: list[dict]) -> None:
    table.setRowCount(len(processes))
    for row, process in enumerate(processes):
        values = (
            process.get("name", "Unknown"),
            str(process.get("pid", "—")),
            process.get("username", "—"),
            f"{process.get('cpu', 0):.1f}%",
            format_bytes(process.get("memory", 0)),
            process.get("status", "—"),
        )
        for column, value in enumerate(values):
            item = QTableWidgetItem(value)
            if column in (1, 3, 4):
                item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
            if column == 3 and process.get("cpu", 0) >= 25:
                item.setForeground(Qt.GlobalColor.yellow)
            if column == 0:
                item.setForeground(Qt.GlobalColor.white)
            table.setItem(row, column, item)


def format_bytes(value: int | float) -> str:
    size = float(value)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024 or unit == "TB":
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"