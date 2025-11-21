from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt5.QtGui import QPainter, QLinearGradient, QColor
from PyQt5.QtCore import Qt, QRect

class SpectralScale(QWidget):
    """Widget to display spectral color scale: Yellow -> Orange -> Red -> Purple -> Blue"""
    
    def __init__(self):
        super().__init__()
        self.setFixedHeight(80)
        self.setMinimumWidth(200)
        
        # Style
        self.setStyleSheet("""
            QWidget {
                background-color: #000000;
            }
            QLabel {
                color: #FFFFFF;
                font-family: "Segoe UI", sans-serif;
                font-size: 10px;
            }
        """)
        
        layout = QVBoxLayout()
        layout.setContentsMargins(5, 5, 5, 5)
        layout.setSpacing(3)
        
        # Title
        title = QLabel("SPECTRAL SCALE")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Gradient bar will be painted in paintEvent
        layout.addStretch()
        
        # Labels
        labels_layout = QVBoxLayout()
        labels_layout.setSpacing(0)
        
        low_label = QLabel("Low Frequency")
        low_label.setAlignment(Qt.AlignLeft)
        low_label.setStyleSheet("color: #FFFF00;")  # Yellow
        
        high_label = QLabel("High Frequency")
        high_label.setAlignment(Qt.AlignRight)
        high_label.setStyleSheet("color: #0000FF;")  # Blue
        
        labels_layout.addWidget(low_label)
        labels_layout.addWidget(high_label)
        
        layout.addLayout(labels_layout)
        self.setLayout(layout)
    
    def paintEvent(self, event):
        """Draw the spectral gradient bar."""
        super().paintEvent(event)
        
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Define gradient rectangle
        gradient_rect = QRect(10, 30, self.width() - 20, 20)
        
        # Create linear gradient: Yellow -> Orange -> Red -> Purple -> Blue
        gradient = QLinearGradient(gradient_rect.left(), 0, gradient_rect.right(), 0)
        gradient.setColorAt(0.0, QColor(255, 255, 0))    # Yellow
        gradient.setColorAt(0.25, QColor(255, 165, 0))   # Orange
        gradient.setColorAt(0.5, QColor(255, 0, 0))      # Red
        gradient.setColorAt(0.75, QColor(128, 0, 128))   # Purple
        gradient.setColorAt(1.0, QColor(0, 0, 255))      # Blue
        
        # Draw gradient
        painter.fillRect(gradient_rect, gradient)
        
        # Draw border
        painter.setPen(QColor(255, 255, 255, 128))
        painter.drawRect(gradient_rect)
