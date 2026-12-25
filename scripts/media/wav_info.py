#!/usr/bin/env python3
# wav_info.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 wav_info.py FILE.wav
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, wave
def main():
    p=argparse.ArgumentParser(description="Channels, sample rate, and duration of a WAV file.")
    p.add_argument("file"); a=p.parse_args()
    with wave.open(a.file,"rb") as w:
        frames=w.getnframes(); rate=w.getframerate()
        print(f"channels: {w.getnchannels()}"); print(f"sample_rate: {rate} Hz")
        print(f"sample_width: {w.getsampwidth()} bytes"); print(f"duration: {frames/rate:.3f} s")
if __name__=="__main__": main()
