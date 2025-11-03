# FLAC to WAV Converter

Converts FLAC audio files to WAV format optimized for Rekordbox/CDJ compatibility.

## Requirements

- Python 3
- ffmpeg

Install ffmpeg:
- macOS: `brew install ffmpeg`
- Linux: `sudo apt install ffmpeg`
- Windows: Download from https://ffmpeg.org/download.html

## Usage

1. Place your FLAC files in the `Input/` folder
2. Run the conversion:
```bash
python3 convert.py
```
3. Converted WAV files will be saved in the `Output/` folder

## Output Format

- Format: WAV
- Sample Rate: 44100 Hz (CD quality)
- Bit Depth: 16-bit
- Channels: Stereo (2 channels)

