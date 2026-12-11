"""Python ↔ QML: the item list and its actions. Logic stays in core.py."""

from PySide6.QtCore import Property, QObject, Signal, Slot

from ..core import Items


class Backend(QObject):
    itemsChanged = Signal()
    message = Signal(str)  # shown as a toast

    def __init__(self, items: Items | None = None, parent=None):
        super().__init__(parent)
        self._items = items or Items()

    @Property("QVariantList", notify=itemsChanged)
    def items(self):
        return self._items.all()

    @Slot(str)
    def add(self, text):
        try:
            self._items.add(text)
        except ValueError:
            self.message.emit("Type something first")
            return
        self.itemsChanged.emit()

    @Slot(int)
    def remove(self, index):
        try:
            item = self._items.remove(index)
        except IndexError:
            return
        self.itemsChanged.emit()
        self.message.emit(f"Removed “{item}”")
