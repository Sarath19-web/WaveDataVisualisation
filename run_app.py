import argparse
import sys
import os
# from PySide6.QtWidgets import QApplication
from vispy import app
from core.pipeline import run_analysis
# from ui.main_window import MainWindow
from config.settings import DATASETS_DIR, AUDIO_DIR

def main():
    parser = argparse.ArgumentParser(description="Seeing Birdsong Clone")
    parser.add_argument("--analyze", type=str, help="Path to audio file to analyze")
    parser.add_argument("--demo", type=str, help="Path to audio file to demo (analyzes if needed)")
    args = parser.parse_args()

    if args.analyze:
        print(f"Analyzing {args.analyze}...")
        output_path = run_analysis(args.analyze, DATASETS_DIR)
        print(f"Analysis complete. Dataset saved to {output_path}")

    elif args.demo:
        audio_path = args.demo
        # Remove any audio extension and add .npz
        filename = os.path.splitext(os.path.basename(audio_path))[0] + ".npz"
        dataset_path = os.path.join(DATASETS_DIR, filename)
        
        if not os.path.exists(dataset_path):
            print(f"Dataset not found for {audio_path}. Analyzing first...")
            dataset_path = run_analysis(audio_path, DATASETS_DIR)
        
        print(f"Starting demo with {dataset_path}...")
        
        # VisPy + PyQt5 setup
        from PyQt5.QtWidgets import QApplication
        from ui.main_window import MainWindow
        app.use_app('pyqt5')
        qapp = QApplication(sys.argv)
        window = MainWindow(dataset_path)
        window.show()
        sys.exit(qapp.exec())
        
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
