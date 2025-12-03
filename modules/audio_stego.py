from pydub import AudioSegment
from pydub.utils import which
import numpy as np
import os

# ---------- FFmpeg Check ----------
if not which("ffmpeg"):
    print("[!] FFmpeg not found! MP3 support requires FFmpeg.")
    print("    Windows: https://ffmpeg.org/download.html")
    print("    Linux  : sudo apt install ffmpeg")
    raise SystemExit("[✗] Install FFmpeg and try again.")


# ---------- Helpers ----------
def _audio_to_samples(audio_path):
    """
    Load MP3 or WAV and convert to mono 16-bit PCM samples (numpy array).
    """
    try:
        audio = AudioSegment.from_file(audio_path)
    except Exception as e:
        raise ValueError(f"[✗] Unable to load audio file: {audio_path}\n{e}")

    # Convert to mono and standard frame rate
    audio = audio.set_channels(1)
    audio = audio.set_frame_rate(44100)

    samples = np.array(audio.get_array_of_samples(), dtype=np.int16)
    return samples, audio.frame_rate, audio.sample_width, audio.channels


def _samples_to_audio(samples, frame_rate, sample_width, channels, out_path):
    """
    Write modified samples back as WAV or MP3 depending on extension.
    """
    audio = AudioSegment(
        samples.tobytes(),
        frame_rate=frame_rate,
        sample_width=sample_width,
        channels=channels
    )

    ext = os.path.splitext(out_path)[1].lower()

    if ext == ".mp3":
        audio.export(out_path, format="mp3", bitrate="192k")
    elif ext == ".wav":
        audio.export(out_path, format="wav")
    else:
        print("[!] Unsupported output format. Use .wav or .mp3")
        return

    print(f"[+] Saved modified audio → {out_path}")


# ---------- Hide Text in Audio ----------
def hide_text_in_audio(audio_path, text, output_path):
    text += "###END###"
    binary_data = ''.join(format(ord(char), '08b') for char in text)

    samples, frame_rate, sample_width, channels = _audio_to_samples(audio_path)
    frame_bytes = samples.copy()

    if len(binary_data) > len(frame_bytes):
        print(f"[✗] Message too large: {len(binary_data)} bits but audio has {len(frame_bytes)} capacity.")
        return

    # Encode LSB
    for i in range(len(binary_data)):
        frame_bytes[i] = (frame_bytes[i] & ~1) | int(binary_data[i])

    _samples_to_audio(frame_bytes, frame_rate, sample_width, channels, output_path)
    print(f"[✓] Hidden text successfully saved inside audio: {output_path}")


# ---------- Extract Text From Audio ----------
def extract_text_from_audio(audio_path):
    samples, _, _, _ = _audio_to_samples(audio_path)
    frame_bytes = samples.copy()

    extracted_bits = []
    for sample in frame_bytes:
        extracted_bits.append(str(sample & 1))

    # Convert bits to characters
    chars = []
    for i in range(0, len(extracted_bits), 8):
        byte = ''.join(extracted_bits[i:i+8])
        try:
            chars.append(chr(int(byte, 2)))
        except:
            chars.append("?")

    decoded = ''.join(chars)
    
    # Support multiple delimiters from different steganography tools
    delimiters = [
        "###END###",           # Obscura default
        "\x00\x00\x00",        # Null bytes (common)
        "EOF",                 # Simple EOF marker
        "<<<END>>>",           # Alternative marker
        "---END---",           # Another alternative
    ]
    
    found = False
    found_delimiter = None
    
    # Check all delimiters
    for delim in delimiters:
        if delim in decoded:
            message = decoded.split(delim)[0]
            
            # Validate the extracted message to avoid false positives
            if len(message) > 0:
                printable_count = sum(1 for c in message if 32 <= ord(c) <= 126 or c in ['\n', '\t', '\r'])
                printable_pct = (printable_count / len(message) * 100)
                
                # If message is very short or has low printable ratio with null delimiter, it might be false positive
                if len(message) < 3 and delim == "\x00\x00\x00":
                    continue
                elif printable_pct < 30 and delim == "\x00\x00\x00":
                    continue
                else:
                    found = True
                    found_delimiter = delim
                    print("\n[+] Extracted Text:\n")
                    print(message)
                    break
    
    if not found:
        # Show preview of extracted data to help diagnose the issue
        print("[!] No valid delimiter found.")
        print("[*] Showing first 500 characters of extracted LSB data:")
        print("-" * 60)
        
        preview = decoded[:500]
        # Count printable vs non-printable characters
        printable_count = sum(1 for c in preview if 32 <= ord(c) <= 126 or c in ['\n', '\t', '\r'])
        printable_pct = (printable_count / len(preview) * 100) if preview else 0
        
        # Display preview with special characters shown
        display = ""
        for char in preview:
            if 32 <= ord(char) <= 126 or char in ['\n', '\t']:
                display += char
            elif char == '\r':
                display += '\\r'
            elif char == '\0':
                display += '\\0'
            else:
                display += f'[{ord(char)}]'
        
        print(display)
        print("-" * 60)
        print(f"[*] Printable characters: {printable_count}/{len(preview)} ({printable_pct:.1f}%)")
        
        if printable_pct < 50:
            print("\n[!] WARNING: Less than 50% printable characters detected!")
            print("    Possible reasons:")
            print("    1. No steganography data in this audio file")
            print("    2. Audio was created with a different steganography tool")
            print("    3. Audio was re-encoded after data was embedded (MP3 compression)")
            print("    4. Different extraction method required")
        else:
            print("\n[*] Data appears to contain text, but uses an unknown delimiter.")
            print("    Try manually inspecting the preview above for the hidden message.")

