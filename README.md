# Obscura

> **Hide Anything. Reveal Everything.**

**Obscura** is a powerful, cross-platform steganography suite designed for security researchers, CTF players, and privacy enthusiasts. It allows you to conceal secret text or arbitrary files within **Images**, **Audio**, and **Video** files using Least Significant Bit (LSB) encoding.

---

## 🚀 Features

-   **🖼️ Image Steganography**: Embed data into PNG, JPG, and BMP images (Output as PNG to preserve data).
-   **🎵 Audio Steganography**: Hide secrets in WAV and MP3 audio files.
-   **🎥 Video Steganography**: Frame-by-frame data embedding in MP4, AVI, and MKV videos.
-   **📁 Universal File Embedding**: Automatically wraps **any file type** (PDF, ZIP, EXE, etc.) into a Base64 payload for embedding.
-   **💻 Cross-Platform**: Fully compatible with **Linux**, **Windows**, and **macOS**.

---

## 🛠️ Installation

### Prerequisites
-   **Python 3.8+**
-   **FFmpeg** (Required for audio/video processing)

### 1. Clone the Repository
```bash
git clone https://github.com/Ayushman-Prajapati/obscura.git
cd obscura
```

### 2. Install Dependencies
**Linux / macOS:**
```bash
# Install FFmpeg
sudo apt install ffmpeg         # Debian/Ubuntu
brew install ffmpeg             # macOS

# Install Python packages
pip3 install -r requirements.txt
```

**Windows:**
1.  Download and install [FFmpeg](https://ffmpeg.org/download.html) and add it to your System PATH.
2.  Install Python packages:
    ```powershell
    pip install -r requirements.txt
    ```

---

## 📖 Usage

Obscura is designed to be simple and interactive. Just run the main script:

```bash
python obscura.py
```

Follow the on-screen menu to **Hide** or **Extract** data.

### 🔄 Workflow

```mermaid
graph TD
    Start([Start Obscura]) --> Menu{Main Menu}
    Menu -->|1. Hide Data| Input[Select Input Type]
    Input -->|Text| Payload[Enter Text]
    Input -->|File| Payload[Select File to Embed]
    Payload --> Carrier[Select Carrier Media\n(Image/Audio/Video)]
    Carrier --> Process[Processing...]
    Process --> Output([Save Stego File])
    
    Menu -->|2. Extract Data| Extract[Select Carrier Type]
    Extract --> StegoFile[Input Stego File]
    StegoFile --> Reveal([Reveal Secret Data])
```

---

## 📊 Supported Formats

| Module | Supported Inputs | Output Format | Technique |
| :--- | :--- | :--- | :--- |
| **Image** | PNG, JPG, JPEG, BMP | `.png` | LSB (Pixel-wise) |
| **Audio** | WAV, MP3 | `.wav` / `.mp3` | LSB (Sample-wise) |
| **Video** | MP4, AVI, MKV | `.avi` | LSB (Frame-wise) |

---

## ⚠️ Disclaimer

This tool is intended for **educational and research purposes only**. The author is not responsible for any misuse of this tool. Please use it responsibly and adhere to your local laws and regulations regarding data privacy and encryption.

---

## 👤 Author

**Ayushman Prajapati**
-   [GitHub Profile](https://github.com/Ayushman-Prajapati)

---
