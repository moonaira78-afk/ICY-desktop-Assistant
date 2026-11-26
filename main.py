import sys
from pynput import keyboard
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QObject, Signal, Slot
from ui.main_window import MainWindow


class HotkeyController(QObject):
    toggle_requested = Signal()

    def __init__(self, window):
        super().__init__()
        self.window = window
        self.toggle_requested.connect(self.toggle_window)

    @Slot()
    def toggle_window(self):
        if self.window.isVisible():
            self.window.hide()
        else:
            self.window.show()
            self.window.raise_()
            self.window.activateWindow()


app = QApplication(sys.argv)
app.setQuitOnLastWindowClosed(False)

window = MainWindow()
controller = HotkeyController(window)

hotkey = keyboard.GlobalHotKeys({
    '<ctrl>+k': controller.toggle_requested.emit
})

hotkey.start()
window.show()

try:
    sys.exit(app.exec())
finally:
    hotkey.stop()