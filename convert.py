#!/usr/bin/env python3
"""
FLAC to WAV Converter for Rekordbox/CDJ compatibility
Converts FLAC files from Input/ folder to WAV files in Output/ folder
"""

import os
import subprocess
import sys
from pathlib import Path

# Configuration for CDJ compatibility
OUTPUT_FORMAT = "wav"
OUTPUT_BIT_DEPTH = 16
OUTPUT_SAMPLE_RATE = 44100  # CD quality, standard for CDJs
OUTPUT_CHANNELS = 2  # Stereo

INPUT_DIR = Path("Input")
OUTPUT_DIR = Path("Output")


def check_ffmpeg():
    """Check if ffmpeg is installed and available."""
    try:
        subprocess.run(
            ["ffmpeg", "-version"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=True
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def convert_flac_to_wav(input_file, output_file):
    """
    Convert a single FLAC file to WAV format.
    
    Args:
        input_file: Path to input FLAC file
        output_file: Path to output WAV file
        
    Returns:
        True if conversion successful, False otherwise
    """
    try:
        # ffmpeg command for CDJ-compatible WAV:
        # -i: input file
        # -ar: sample rate (44100 Hz = CD quality)
        # -ac: channels (2 = stereo)
        # -sample_fmt: sample format (s16 = 16-bit signed integer)
        # -y: overwrite output file if it exists
        cmd = [
            "ffmpeg",
            "-i", str(input_file),
            "-ar", str(OUTPUT_SAMPLE_RATE),
            "-ac", str(OUTPUT_CHANNELS),
            "-sample_fmt", "s16",
            "-y",  # Overwrite if exists
            str(output_file)
        ]
        
        result = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        if result.returncode == 0:
            return True
        else:
            print(f"Error converting {input_file.name}: {result.stderr}", file=sys.stderr)
            return False
            
    except Exception as e:
        print(f"Exception converting {input_file.name}: {e}", file=sys.stderr)
        return False


def main():
    """Main conversion function."""
    # Check if ffmpeg is available
    if not check_ffmpeg():
        print("Error: ffmpeg is not installed or not in PATH.", file=sys.stderr)
        print("Please install ffmpeg:", file=sys.stderr)
        print("  macOS: brew install ffmpeg", file=sys.stderr)
        print("  Linux: sudo apt install ffmpeg (or equivalent)", file=sys.stderr)
        print("  Windows: Download from https://ffmpeg.org/download.html", file=sys.stderr)
        sys.exit(1)
    
    # Check if Input directory exists
    if not INPUT_DIR.exists():
        print(f"Error: Input directory '{INPUT_DIR}' does not exist.", file=sys.stderr)
        sys.exit(1)
    
    # Create Output directory if it doesn't exist
    OUTPUT_DIR.mkdir(exist_ok=True)
    
    # Find all FLAC files in Input directory
    flac_files = list(INPUT_DIR.glob("*.flac"))
    
    if not flac_files:
        print(f"No FLAC files found in '{INPUT_DIR}' directory.")
        sys.exit(0)
    
    print(f"Found {len(flac_files)} FLAC file(s) to convert.")
    print(f"Output format: {OUTPUT_FORMAT.upper()}, {OUTPUT_SAMPLE_RATE}Hz, {OUTPUT_BIT_DEPTH}-bit, {OUTPUT_CHANNELS} channels")
    print("-" * 60)
    
    # Convert each file
    successful = 0
    failed = 0
    
    for i, flac_file in enumerate(flac_files, 1):
        # Create output filename (replace .flac with .wav)
        wav_file = OUTPUT_DIR / flac_file.name.replace(".flac", ".wav")
        
        print(f"[{i}/{len(flac_files)}] Converting: {flac_file.name}")
        
        if convert_flac_to_wav(flac_file, wav_file):
            successful += 1
            print(f"  ✓ Success: {wav_file.name}")
        else:
            failed += 1
            print(f"  ✗ Failed: {flac_file.name}")
    
    print("-" * 60)
    print(f"Conversion complete!")
    print(f"  Successful: {successful}")
    print(f"  Failed: {failed}")
    
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()


