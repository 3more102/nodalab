from PyQt6.QtCore import Qt


def rotation_delta(event):
    """Clockwise screen degrees. Qt maps Command to Control on macOS."""
    if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
        if event.key() in (Qt.Key.Key_Plus, Qt.Key.Key_Equal):
            return 90
        if event.key() in (Qt.Key.Key_Minus, Qt.Key.Key_Underscore):
            return -90
    return 0
