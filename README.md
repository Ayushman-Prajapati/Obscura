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
    
### 📂 Directory Structure

Obscura automatically creates the following directories:
-   `steg_inputs/`: Place your source files here (images, audio, video, text).
-   `steg_outputs/`: The processed files (stego-images, etc.) will be saved here.

### ⚡ Quick Start with Sample Data

Don't have files to test? No problem!
1.  Run `python obscura.py`
2.  Select **Option 4: Generate Sample Data**
3.  This will create:
    -   `steg_inputs/text/sample_secret.txt`
    -   `steg_inputs/images/sample_image.png`
4.  Now you can use these to test the "Hide Data" feature immediately.

### 🔄 Workflow

```mermaid
graph TD
    Start([Start Obscura]) --> MainMenu{Main Menu}
    
    %% Hide Data Path
    MainMenu -->|1. Hide Data| InputType{Select Input}
    InputType -->|Text| EnterText[Enter Secret Text]
    InputType -->|File| SelectFile[Select File to Embed]
    
    EnterText --> SelectCarrier{Select Carrier}
    SelectFile --> SelectCarrier
    
    SelectCarrier -->|Image| EmbedImage[Embed in Image]
    SelectCarrier -->|Audio| EmbedAudio[Embed in Audio]
    SelectCarrier -->|Video| EmbedVideo[Embed in Video]
    
    EmbedImage --> ProcessHide[Processing...]
    EmbedAudio --> ProcessHide
    EmbedVideo --> ProcessHide
    
    ProcessHide --> SaveOutput([Save Stego File])
    
    %% Extract Data Path
    MainMenu -->|2. Extract Data| SelectExtractCarrier{Select Carrier}
    
    SelectExtractCarrier -->|Image| InputImage[Input Stego Image]
    SelectExtractCarrier -->|Audio| InputAudio[Input Stego Audio]
    SelectExtractCarrier -->|Video| InputVideo[Input Stego Video]
    
    InputImage --> ProcessExtract[Processing...]
    InputAudio --> ProcessExtract
    InputVideo --> ProcessExtract
    
    ProcessExtract --> RevealData([Reveal Secret Data])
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
