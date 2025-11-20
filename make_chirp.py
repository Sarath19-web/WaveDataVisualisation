import os
import wave
import struct
import math

def create_chirp():
    # Ensure directory exists
    output_dir = r"data\audio"
    os.makedirs(output_dir, exist_ok=True)
    
    sr = 44100
    duration = 5.0
    fname = os.path.join(output_dir, "test_chirp.wav")
    
    print(f"Generating chirp to {fname}...")
    
    with wave.open(fname, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        
        maxamp = int(32767 * 0.5)
        total_samples = int(sr * duration)
        
        for i in range(total_samples):
            t = i / sr
            # Frequency sweep from 400 to 2000 Hz
            freq = 400 + 1600 * (t / duration)
            sample = int(maxamp * math.sin(2 * math.pi * freq * t))
            wf.writeframes(struct.pack("<h", sample))
            
    print("WAV_WRITTEN", fname)

if __name__ == "__main__":
    create_chirp()
