# Seeing Birdsong Clone

A Python real-time 3D birdsong visualizer inspired by Lucio Arese’s “Seeing Birdsong.”

## Setup

1.  **Create a Virtual Environment:**
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### 1. Generate Test Audio
Run the included script to generate a test chirp file:
```bash
python make_chirp.py
```
This will create `data/audio/test_chirp.wav`.

### 2. Analyze Audio
Run the analysis pipeline to extract features and save the dataset:
```bash
python run_app.py --analyze data/audio/test_chirp.wav
```
This saves `.npz` and `.json` files in `data/datasets/`.

### 3. Run Demo
Launch the 3D visualization:
```bash
python run_app.py --demo data/audio/test_chirp.wav
```

## Controls
-   **Play/Pause/Restart**: Control audio playback and visualization.
-   **Point Size**: Adjust the size of the visualization particles.
-   **Camera Speed**: Adjust the speed of the automatic camera orbit.
-   **Trail Length**: Adjust the length of the particle trails.

## Troubleshooting
-   **VisPy/PyQt6 Issues**: Ensure you have a working OpenGL driver. If you encounter backend errors, try installing `PySide6` instead of `PyQt6` and update `requirements.txt`.
-   **Audio Issues**: Ensure `sounddevice` is correctly installed and your audio output is configured.

## Project Structure
-   `core/`: Core logic for audio loading, feature extraction, and reduction.
-   `models/`: Specific models for dimensionality reduction.
-   `vis/`: Visualization logic using VisPy.
-   `ui/`: PyQt6 user interface.
-   `data/`: Storage for audio and datasets.
