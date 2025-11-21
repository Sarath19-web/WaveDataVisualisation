from PyQt5.QtWidgets import QMainWindow, QWidget, QGridLayout, QVBoxLayout
from vispy import scene
from .control_panel import ControlPanel
from vis.graph_timbre import TimbreGraph
from vis.graph_pitch_class import PitchClassGraph
from vis.graph_centroid_amp import CentroidAmpGraph
from core.dataset_io import load_dataset
from PyQt5.QtCore import QTimer
import sounddevice as sd
import soundfile as sf
import numpy as np

class MainWindow(QMainWindow):
    def __init__(self, dataset_path: str):
        super().__init__()
        self.setWindowTitle("Seeing Birdsong Clone")
        self.resize(1400, 600)
        self.setStyleSheet("background-color: #000000;")
        
        # Load Data
        self.result = load_dataset(dataset_path)
        self.audio_data, self.fs = sf.read(self.result.audio_path)
        
        # Setup UI
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        central.setLayout(layout)
        
        # VisPy Canvas
        self.canvas = scene.SceneCanvas(keys='interactive', show=True, bgcolor='black')
        
        # Create grid layout in VisPy
        grid = self.canvas.central_widget.add_grid(margin=10)
        grid.spacing = 5
        
        self.view_timbre = grid.add_view(row=0, col=0, border_color='black')
        self.view_pitch = grid.add_view(row=0, col=1, border_color='black')
        self.view_amp = grid.add_view(row=0, col=2, border_color='black')
        
        # Embed VisPy
        layout.addWidget(self.canvas.native, stretch=1)
        
        # Controls
        self.controls = ControlPanel()
        layout.addWidget(self.controls, stretch=0)
        
        # Graphs
        self.g_timbre = TimbreGraph(self.view_timbre, self.result.reduced_timbre, self.result.labels)
        self.g_pitch = PitchClassGraph(self.view_pitch, self.result.reduced_pitch, self.result.labels)
        self.g_amp = CentroidAmpGraph(self.view_amp, self.result.reduced_centroid_amp, self.result.labels)
        
        # Timer & Audio
        self.timer = QTimer()
        self.timer.setInterval(int(1000 / 60))
        self.timer.timeout.connect(self.update_frame)
        self.current_frame = -1  # Start empty
        self.playing = False
        
        # Connect Controls
        self.controls.play_clicked.connect(self.play)
        self.controls.pause_clicked.connect(self.pause)
        self.controls.restart_clicked.connect(self.restart)
        self.controls.params_changed.connect(self.update_params)
        
        # Initial params
        self.update_params(5, 1.0, 50)

    def play(self):
        if not self.playing:
            self.playing = True
            self.timer.start()
            start_sample = int((max(0, self.current_frame) / 60) * self.fs)
            sd.play(self.audio_data[start_sample:], self.fs)

    def pause(self):
        self.playing = False
        self.timer.stop()
        sd.stop()

    def restart(self):
        self.pause()
        self.current_frame = -1
        # Reset plotted frames
        self.g_timbre.reset()
        self.g_pitch.reset()
        self.g_amp.reset()

    def update_frame(self):
        if self.playing:
            self.current_frame += 1
        
        if self.current_frame >= len(self.result.features):
            self.restart()
            return
        
        # Skip if frame is negative
        if self.current_frame < 0:
            return
        
        # Check if current frame has sound (only plot for clear birdsong)
        has_sound = True
        if hasattr(self.result, 'amplitude') and self.result.amplitude is not None:
            # Higher threshold - only plot during strong/clear birdsong
            amplitude_threshold = 0.008  # ~85th percentile
            current_amplitude = self.result.amplitude[self.current_frame]
            has_sound = current_amplitude >= amplitude_threshold
        
        # Only update visualization when there's sound
        if has_sound:
            self.g_timbre.update(self.current_frame)
            self.g_pitch.update(self.current_frame)
            self.g_amp.update(self.current_frame)
        else:
            # During silence, just update camera
            self.g_timbre.camera.update()
            self.g_pitch.camera.update()
            self.g_amp.camera.update()

    def update_params(self, size, speed, trail):
        self.g_timbre.set_params(size, speed, trail)
        self.g_pitch.set_params(size, speed, trail)
        self.g_amp.set_params(size, speed, trail)
