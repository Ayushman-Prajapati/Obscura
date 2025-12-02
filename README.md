# Obscura

**Hide Anything. Reveal Everything.**

Obscura is a Python-based steganography tool that allows you to hide text or files inside Images, Audio, and Video files.

## Features

- **Image Steganography**: Hide data in the Least Significant Bits (LSB) of image pixels.
- **Audio Steganography**: Hide data in the LSB of audio samples (WAV/MP3).
- **Video Steganography**: Hide data in the LSB of video frames.
- **File Embedding**: Automatically wraps any file type as Base64 text to embed it into a carrier.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/yourusername/obscura.git
    cd obscura
    ```

2.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

    *Note: You also need `ffmpeg` installed on your system for audio/video processing.*

## Usage

Run the main script:

```bash
python obscura.py
```

Follow the interactive menu to:
1.  **Hide data**: Choose what to hide (Text or File) and where to hide it (Image, Audio, or Video).
2.  **Extract data**: Choose the carrier type to extract hidden information.

## Disclaimer

This tool is for educational purposes only. Use responsibly.
