from __future__ import annotations

import sys
from pathlib import Path
from typing import Optional

from PyQt6.QtCore import QEvent, QPoint, QThread, QTimer, Qt, pyqtSignal
from PyQt6.QtGui import QAction, QContextMenuEvent, QCursor, QPixmap
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow, QMenu
from pynput import keyboard

def get_asset_dir() -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / "assets"
    return Path(__file__).resolve().parent / "assets"


ASSET_DIR = get_asset_dir()
LEFT_CLUSTER = {"q", "w", "e", "a", "s", "d", "z", "x", "c"}
RIGHT_CLUSTER = {"u", "i", "o", "j", "k", "l", "n", "m", ",", ".", "/"}


class KeyboardListenerThread(QThread):
    key_detected = pyqtSignal(str)

    def run(self) -> None:
        def on_press(key: keyboard.Key | keyboard.KeyCode) -> None:
            cluster = self._cluster_for(key)
            if cluster:
                self.key_detected.emit(cluster)

        with keyboard.Listener(on_press=on_press) as listener:
            listener.join()

    @staticmethod
    def _cluster_for(key: keyboard.Key | keyboard.KeyCode) -> Optional[str]:
        char = getattr(key, "char", None)
        if char:
            lowered = char.lower()
            if lowered in LEFT_CLUSTER:
                return "left"
            if lowered in RIGHT_CLUSTER:
                return "right"
            return "both"

        if key in {keyboard.Key.space, keyboard.Key.enter, keyboard.Key.backspace, keyboard.Key.delete, keyboard.Key.tab}:
            return "both"
        return None


class DesktopPetWidget(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.asset_paths = {
            "idle": ASSET_DIR / "naruto_idle.png",
            "left": ASSET_DIR / "naruto_left_strike.png",
            "right": ASSET_DIR / "naruto_right_strike.png",
            "both": ASSET_DIR / "naruto_both_active.png",
        }
        self.current_state = "idle"
        self.drag_offset: Optional[QPoint] = None

        self.setWindowTitle("Baby Naruto Desktop Companion")
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.SubWindow
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)
        self.setContextMenuPolicy(Qt.ContextMenuPolicy.DefaultContextMenu)

        self.sprite_label = QLabel(self)
        self.sprite_label.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.sprite_label.installEventFilter(self)
        self.setCentralWidget(self.sprite_label)

        self.idle_timer = QTimer(self)
        self.idle_timer.setSingleShot(True)
        self.idle_timer.setInterval(150)
        self.idle_timer.timeout.connect(lambda: self.set_state("idle"))

        self.listener_thread = KeyboardListenerThread(self)
        self.listener_thread.key_detected.connect(self.handle_key_event)

        self.set_state("idle")
        self.move(40, 40)
        self.listener_thread.start()

    def set_state(self, state: str) -> None:
        path = self.asset_paths[state]
        pixmap = QPixmap(str(path))
        if pixmap.isNull():
            return
        self.current_state = state
        self.sprite_label.setPixmap(pixmap)
        self.sprite_label.setFixedSize(pixmap.size())
        self.setFixedSize(pixmap.size())

    def handle_key_event(self, cluster: str) -> None:
        state = {"left": "left", "right": "right", "both": "both"}.get(cluster, "both")
        self.set_state(state)
        self.idle_timer.start()

    def contextMenuEvent(self, event: QContextMenuEvent) -> None:
        menu = QMenu(self)
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(QApplication.instance().quit)
        menu.addAction(exit_action)
        menu.exec(event.globalPos())

    def eventFilter(self, source: object, event: QEvent) -> bool:
        if source is self.sprite_label:
            if event.type() == QEvent.Type.MouseButtonPress and event.button() == Qt.MouseButton.LeftButton:
                self.drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
                return True
            if event.type() == QEvent.Type.MouseMove and self.drag_offset is not None:
                self.move(event.globalPosition().toPoint() - self.drag_offset)
                return True
            if event.type() == QEvent.Type.MouseButtonRelease:
                self.drag_offset = None
                return True
        return super().eventFilter(source, event)

    def closeEvent(self, event) -> None:  # type: ignore[override]
        if self.listener_thread.isRunning():
            self.listener_thread.requestInterruption()
            self.listener_thread.quit()
            self.listener_thread.wait(1000)
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DesktopPetWidget()
    window.show()
    sys.exit(app.exec())
