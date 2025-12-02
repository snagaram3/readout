"""
Floating window UI for displaying summaries
"""

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QScrollArea,
    QPushButton, QHBoxLayout
)
from PyQt6.QtCore import Qt, QTimer, QPoint
from PyQt6.QtGui import QFont, QPalette, QColor


class FloatingWindow(QWidget):
    """Non-obstructive floating window for displaying summaries"""

    def __init__(self):
        super().__init__()
        self.init_ui()
        self.auto_hide_timer = QTimer()
        self.auto_hide_timer.timeout.connect(self.hide)

    def init_ui(self):
        """Initialize the UI components"""
        # Window properties
        self.setWindowTitle("Readout Summary")
        self.setWindowFlags(
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.Tool
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        # Set initial size and position (top-right corner)
        self.setFixedWidth(400)
        self.setMaximumHeight(600)
        self.position_window()

        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Container widget with rounded corners and shadow effect
        container = QWidget()
        container.setStyleSheet("""
            QWidget {
                background-color: rgba(40, 40, 40, 240);
                border-radius: 12px;
                border: 1px solid rgba(80, 80, 80, 180);
            }
        """)

        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(16, 12, 16, 12)
        container_layout.setSpacing(8)

        # Header with title and close button
        header_layout = QHBoxLayout()
        header_layout.setSpacing(8)

        self.title_label = QLabel("📖 Summary")
        self.title_label.setFont(QFont("SF Pro", 13, QFont.Weight.Bold))
        self.title_label.setStyleSheet("color: rgba(255, 255, 255, 220);")
        header_layout.addWidget(self.title_label)

        header_layout.addStretch()

        # Close button
        close_btn = QPushButton("✕")
        close_btn.setFixedSize(24, 24)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(80, 80, 80, 120);
                border: none;
                border-radius: 12px;
                color: rgba(255, 255, 255, 180);
                font-size: 14px;
                padding: 0px;
            }
            QPushButton:hover {
                background-color: rgba(100, 100, 100, 160);
            }
        """)
        close_btn.clicked.connect(self.hide)
        header_layout.addWidget(close_btn)

        container_layout.addLayout(header_layout)

        # Scroll area for content
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: transparent;
            }
            QScrollBar:vertical {
                background: rgba(60, 60, 60, 100);
                width: 8px;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical {
                background: rgba(120, 120, 120, 160);
                border-radius: 4px;
                min-height: 20px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)

        # Content label
        self.content_label = QLabel()
        self.content_label.setWordWrap(True)
        self.content_label.setTextFormat(Qt.TextFormat.PlainText)
        self.content_label.setFont(QFont("SF Pro", 12))
        self.content_label.setStyleSheet("""
            color: rgba(240, 240, 240, 230);
            padding: 8px;
            line-height: 1.5;
        """)
        self.content_label.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)

        scroll_area.setWidget(self.content_label)
        container_layout.addWidget(scroll_area)

        main_layout.addWidget(container)
        self.setLayout(main_layout)

        # Initially hidden
        self.hide()

    def position_window(self):
        """Position the window in the top-right corner with margin"""
        from PyQt6.QtWidgets import QApplication
        screen = QApplication.primaryScreen().geometry()
        margin = 20
        x = screen.width() - self.width() - margin
        y = margin + 30  # Account for menu bar
        self.move(x, y)

    def show_summary(self, summary):
        """Display a summary in the floating window"""
        self.title_label.setText("📖 Summary")
        self.content_label.setText(summary)
        self.adjust_height()
        self.show()
        self.raise_()
        self.activateWindow()

        # Auto-hide after 30 seconds
        self.auto_hide_timer.start(30000)

    def show_loading(self):
        """Show loading state"""
        self.title_label.setText("📖 Generating Summary...")
        self.content_label.setText("Please wait...")
        self.setFixedHeight(120)
        self.show()
        self.raise_()

    def show_error(self, error_message):
        """Display an error message"""
        self.title_label.setText("⚠️ Error")
        self.content_label.setText(error_message)
        self.setFixedHeight(150)
        self.show()
        self.raise_()

        # Auto-hide errors after 5 seconds
        self.auto_hide_timer.start(5000)

    def adjust_height(self):
        """Adjust window height based on content"""
        # Calculate required height
        content_height = self.content_label.sizeHint().height()
        total_height = min(content_height + 100, 600)
        self.setFixedHeight(total_height)

    def hide(self):
        """Hide the window"""
        self.auto_hide_timer.stop()
        super().hide()

    def mousePressEvent(self, event):
        """Allow dragging the window"""
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()

    def mouseMoveEvent(self, event):
        """Handle window dragging"""
        if event.buttons() == Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_position)
            event.accept()
