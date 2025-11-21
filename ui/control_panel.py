from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QSlider, QLabel, QSpinBox, QFrame, QCheckBox
from PyQt5.QtCore import Qt, pyqtSignal
from .spectral_scale import SpectralScale

class ControlPanel(QWidget):
    play_clicked = pyqtSignal()
    pause_clicked = pyqtSignal()
    restart_clicked = pyqtSignal()
    params_changed = pyqtSignal(int, float, int) # size, speed, trail
    fade_toggled = pyqtSignal(bool)  # New signal for fade toggle

    def __init__(self):
        super().__init__()
        # Global style for the panel
        self.setStyleSheet("""
            QWidget {
                background-color: #000000;
                color: #FFFFFF;
                font-family: "Segoe UI", sans-serif;
                font-size: 12px;
            }
            QPushButton {
                background-color: #000000;
                color: #FFFFFF;
                border: 1px solid #FFFFFF;
                padding: 5px 15px;
                text-transform: uppercase;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #222222;
            }
            QPushButton:pressed {
                background-color: #444444;
            }
            QSlider::groove:horizontal {
                border: 1px solid #333333;
                height: 4px;
                background: #000000;
                margin: 2px 0;
            }
            QSlider::handle:horizontal {
                background: #FFFFFF;
                border: 1px solid #FFFFFF;
                width: 12px;
                height: 12px;
                margin: -5px 0;
                border-radius: 0px;
            }
            QLabel {
                color: #FFFFFF;
                font-weight: normal;
            }
            QSpinBox {
                background-color: #000000;
                color: #FFFFFF;
                border: 1px solid #FFFFFF;
                padding: 2px;
            }
        """)
        
        layout = QHBoxLayout()
        layout.setContentsMargins(20, 10, 20, 10)
        layout.setSpacing(30)
        
        # --- Playback Controls ---
        playback_layout = QHBoxLayout()
        playback_layout.setSpacing(10)
        
        self.btn_play = QPushButton("PLAY")
        self.btn_pause = QPushButton("PAUSE")
        self.btn_restart = QPushButton("RESTART")
        
        playback_layout.addWidget(self.btn_play)
        playback_layout.addWidget(self.btn_pause)
        playback_layout.addWidget(self.btn_restart)
        
        layout.addLayout(playback_layout)
        
        # --- Sliders ---
        
        # Point Size
        self.slider_size = self.create_slider_group("POINT SIZE", 1, 20, 5)
        layout.addWidget(self.slider_size['widget'])
        
        # Camera Speed
        self.slider_speed = self.create_slider_group("CAMERA SPEED", 0, 50, 10)
        layout.addWidget(self.slider_speed['widget'])
        
        # Trail Length (Slider + SpinBox)
        self.trail_group = self.create_trail_group("TRAIL LENGTH", 0, 500, 50)
        layout.addWidget(self.trail_group['widget'])
        
        # Fade Toggle (Checkbox)
        self.fade_checkbox = QCheckBox("FADE OLD POINTS (70+)")
        self.fade_checkbox.setChecked(True)  # Enabled by default
        self.fade_checkbox.setStyleSheet("""
            QCheckBox {
                color: #FFFFFF;
                spacing: 5px;
            }
            QCheckBox::indicator {
                width: 15px;
                height: 15px;
                border: 1px solid #FFFFFF;
                background-color: #000000;
            }
            QCheckBox::indicator:checked {
                background-color: #FFFFFF;
            }
        """)
        layout.addWidget(self.fade_checkbox)
        
        # Spectral Scale
        self.spectral_scale = SpectralScale()
        layout.addWidget(self.spectral_scale)
        
        layout.addStretch() # Push everything to the left
        
        self.setLayout(layout)
        
        # Connect signals
        self.btn_play.clicked.connect(self.play_clicked.emit)
        self.btn_pause.clicked.connect(self.pause_clicked.emit)
        self.btn_restart.clicked.connect(self.restart_clicked.emit)
        
        self.slider_size['slider'].valueChanged.connect(self.emit_params)
        self.slider_speed['slider'].valueChanged.connect(self.emit_params)
        self.trail_group['slider'].valueChanged.connect(self.sync_trail_spin)
        self.trail_group['spin'].valueChanged.connect(self.sync_trail_slider)
        self.fade_checkbox.stateChanged.connect(lambda state: self.fade_toggled.emit(state == Qt.Checked))

    def create_slider_group(self, label_text, min_val, max_val, default):
        widget = QWidget()
        l = QVBoxLayout()
        l.setContentsMargins(0, 0, 0, 0)
        l.setSpacing(5)
        
        lbl = QLabel(label_text)
        slider = QSlider(Qt.Horizontal)
        slider.setRange(min_val, max_val)
        slider.setValue(default)
        
        l.addWidget(lbl)
        l.addWidget(slider)
        widget.setLayout(l)
        return {'widget': widget, 'slider': slider}

    def create_trail_group(self, label_text, min_val, max_val, default):
        widget = QWidget()
        l = QVBoxLayout()
        l.setContentsMargins(0, 0, 0, 0)
        l.setSpacing(5)
        
        top_row = QHBoxLayout()
        lbl = QLabel(label_text)
        spin = QSpinBox()
        spin.setRange(min_val, max_val)
        spin.setValue(default)
        spin.setFixedWidth(60)
        
        top_row.addWidget(lbl)
        top_row.addStretch()
        top_row.addWidget(spin)
        
        slider = QSlider(Qt.Horizontal)
        slider.setRange(min_val, max_val)
        slider.setValue(default)
        
        l.addLayout(top_row)
        l.addWidget(slider)
        widget.setLayout(l)
        return {'widget': widget, 'slider': slider, 'spin': spin}

    def sync_trail_spin(self, value):
        self.trail_group['spin'].blockSignals(True)
        self.trail_group['spin'].setValue(value)
        self.trail_group['spin'].blockSignals(False)
        self.emit_params()

    def sync_trail_slider(self, value):
        self.trail_group['slider'].blockSignals(True)
        self.trail_group['slider'].setValue(value)
        self.trail_group['slider'].blockSignals(False)
        self.emit_params()

    def emit_params(self):
        size = self.slider_size['slider'].value()
        speed = self.slider_speed['slider'].value() / 10.0
        trail = self.trail_group['slider'].value()
        self.params_changed.emit(size, speed, trail)
