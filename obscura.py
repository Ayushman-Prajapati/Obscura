#!/usr/bin/env python3
import os, sys, time, shutil, base64

# Safe import for termcolor — fallback to no-color
try:
    from termcolor import colored
except Exception:
    def colored(s, color=None, attrs=None): return s

from modules import image_stego, audio_stego, video_stego, utils

# ---------- Animated banner (same as before) ----------
BANNER_ART = [
r"       /\_/\       ",
r"     _( o.o )_     ",
r"    /  > ^ <  \    ",
r"   /  /     \  \   ",
r"  (  )       (  )  ",
r"   ''         ''   ",
r"    [   HIDDEN   ]    ",
r"     \  SECRET  /    ",
r"      \_______/      ",
]
TAGLINE = "Hide Anything. Reveal Everything. — Obscura"

def clear(): os.system('cls' if os.name == 'nt' else 'clear')
def center_text(line, width):
    if len(line) >= width: return line
    pad = (width - len(line)) // 2
    return ' ' * pad + line

def animate_banner(duration_seconds=2.5, fps=20):
    cols, _ = shutil.get_terminal_size((80, 24))
    typing_text = " O B S C U R A "
    clear()
    typed = ""
    for ch in typing_text:
        typed += ch
        print("\n")
        print(center_text(colored(typed, "cyan", attrs=["bold"]), cols))
        time.sleep(0.06)
        clear()
    frames = int(duration_seconds * fps)
    for i in range(frames):
        offset = int((cols // 2 - 30) * (1 + 0.5 * ( -1 + 2 * (i/frames))))
        clear()
        print("\n")
        for art_line in BANNER_ART:
            out = (" " * max(0, offset)) + art_line
            print(center_text(colored(out, "magenta", attrs=["bold"]), cols))
        pulse = (i % 6) < 3
        tag_col = "yellow" if pulse else None
        print("\n")
        print(center_text(colored(TAGLINE, tag_col), cols))
        time.sleep(1.0 / fps)
    time.sleep(0.2); clear()

def print_static_banner():
    cols, _ = shutil.get_terminal_size((80, 24))
    for art_line in BANNER_ART:
        print(center_text(colored(art_line, "magenta", attrs=["bold"]), cols))
    print("\n" + center_text(colored(TAGLINE, "yellow"), cols) + "\n")

# ---------- Menus ----------
def main_menu():
    print(colored("Choose an action:", "yellow"))
    print("1. Hide data")
    print("2. Extract data")
    print("3. Exit")
    print("4. Generate Sample Data")
    return input(colored("\nEnter choice (1/2/3/4): ", "green")).strip()

def what_to_hide_menu():
    clear(); print_static_banner()
    print(colored("What data do you want to hide?", "yellow"))
    print("1. Text")
    print("2. File (any type)  ← gets Base64-wrapped")
    print("0. Back")
    return input(colored("\nEnter choice (1/2/0): ", "green")).strip()

def where_to_hide_menu():
    clear(); print_static_banner()
    print(colored("Choose a carrier (where to hide):", "yellow"))
    print("1. Image (PNG, JPG, BMP -> PNG)")
    print("2. Audio (WAV, MP3)")
    print("3. Video (MP4, AVI, MKV -> AVI)")
    print("0. Back")
    return input(colored("\nEnter choice (1/2/3/0): ", "green")).strip()

def extract_from_menu():
    clear(); print_static_banner()
    print(colored("Extract from:", "yellow"))
    print("1. Image (PNG, JPG, BMP)")
    print("2. Audio (WAV, MP3)")
    print("3. Video (AVI, MP4, MKV)")
    print("0. Back")
    return input(colored("\nEnter choice (1/2/3/0): ", "green")).strip()

# ---------- Helpers ----------
def ensure_dirs():
    for p in ("steg_inputs/images","steg_inputs/audio","steg_inputs/video","steg_inputs/text",
              "steg_outputs/images","steg_outputs/audio","steg_outputs/video"):
        os.makedirs(p, exist_ok=True)

def pick_text():
    # Either pick a text file or type inline text
    print(colored("\nProvide secret text:", "yellow"))
    print("1. Pick a file from steg_inputs/text")
    print("2. Type it now")
    print("0. Back")
    ch = input("Choice (1/2/0): ").strip()
    if ch == "1":
        path = utils.choose_file("steg_inputs/text")
        if not path: return None
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    elif ch == "2":
        return input("\nEnter text to hide: ")
    elif ch == "0":
        return None
    else:
        print(colored("[!] Invalid choice.", "red")); return None

def pick_file_as_base64():
    fpath = utils.choose_file("steg_inputs")
    if not fpath: return None
    with open(fpath, 'rb') as f:
        b64 = base64.b64encode(f.read()).decode('ascii')
    fname = os.path.basename(fpath)
    # Add a simple header so you can reconstruct later after extraction
    # Format: OBSCURA_FILE::<filename>::<base64-data>
    wrapped = f"OBSCURA_FILE::{fname}::{b64}"
    print(colored(f"[i] Wrapped file '{fname}' as Base64 text for embedding.", "cyan"))
    return wrapped

def do_hide_text_into_carrier(secret_text):
    while True:
        carrier = where_to_hide_menu()
        if carrier == "1":
            img = utils.choose_file("steg_inputs/images")
            if not img: return
            # Force PNG output to prevent data loss from JPEG compression
            base_name = os.path.splitext(os.path.basename(img))[0]
            out = os.path.join("steg_outputs/images", f"stego_{base_name}.png")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            image_stego.hide_text_in_image(img, secret_text, out)
            break
        elif carrier == "2":
            aud = utils.choose_file("steg_inputs/audio")
            if not aud: return
            out = os.path.join("steg_outputs/audio", f"stego_{os.path.basename(aud)}")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            audio_stego.hide_text_in_audio(aud, secret_text, out)
            break
        elif carrier == "3":
            vid = utils.choose_file("steg_inputs/video")
            if not vid: return
            # Force AVI output for FFV1 codec compatibility
            base_name = os.path.splitext(os.path.basename(vid))[0]
            out = os.path.join("steg_outputs/video", f"stego_{base_name}.avi")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            video_stego.hide_text_in_video(vid, secret_text, out)
            break
        elif carrier == "0":
            break
        else:
            print(colored("[!] Invalid option.", "red")); time.sleep(0.8)

def generate_samples():
    print(colored("\n[*] Generating sample data...", "cyan"))
    
    # 1. Sample Text
    text_dir = "steg_inputs/text"
    os.makedirs(text_dir, exist_ok=True)
    text_path = os.path.join(text_dir, "sample_secret.txt")
    if not os.path.exists(text_path):
        with open(text_path, "w", encoding="utf-8") as f:
            f.write("This is a secret message generated by Obscura.\nUse this to test the hiding capabilities!")
        print(colored(f"[+] Created sample text: {text_path}", "green"))
    else:
        print(colored(f"[i] Sample text already exists: {text_path}", "yellow"))

    # 2. Sample Image (Simple gradient)
    img_dir = "steg_inputs/images"
    os.makedirs(img_dir, exist_ok=True)
    img_path = os.path.join(img_dir, "sample_image.png")
    
    if not os.path.exists(img_path):
        try:
            from PIL import Image
            # Create a 200x200 RGB image with a simple gradient
            width, height = 200, 200
            img = Image.new("RGB", (width, height))
            pixels = []
            for y in range(height):
                for x in range(width):
                    # Simple gradient: Red increases with x, Green with y
                    pixels.append((x % 256, y % 256, 100))
            img.putdata(pixels)
            img.save(img_path)
            print(colored(f"[+] Created sample image: {img_path}", "green"))
        except ImportError:
            print(colored("[!] PIL (Pillow) not installed. Cannot generate sample image.", "red"))
        except Exception as e:
            print(colored(f"[!] Failed to generate sample image: {e}", "red"))
    else:
        print(colored(f"[i] Sample image already exists: {img_path}", "yellow"))
        
    print(colored("\n[i] You can now use these files in the 'Hide data' menu.", "cyan"))

# ---------- Main flow ----------
def run_obscura():
    try:
        animate_banner()
    except KeyboardInterrupt:
        clear()
    clear(); print_static_banner()

    while True:
        choice = main_menu()

        if choice == "1":
            # HIDE DATA
            while True:
                what = what_to_hide_menu()
                if what == "1":  # Text
                    secret = pick_text()
                    if secret: do_hide_text_into_carrier(secret)
                    break
                elif what == "2":  # File -> wrap as Base64 text
                    wrapped = pick_file_as_base64()
                    if wrapped: do_hide_text_into_carrier(wrapped)
                    break
                elif what == "0":
                    break
                else:
                    print(colored("[!] Invalid option.", "red")); time.sleep(0.8)

        elif choice == "2":
            # EXTRACT
            src = extract_from_menu()
            if src == "1":
                img = utils.choose_file("steg_outputs/images") or utils.choose_file("steg_inputs/images")
                if img: image_stego.extract_text_from_image(img)
                print(colored("\n[i] If the output starts with 'OBSCURA_FILE::<name>::<base64>', copy the base64 and decode to recover the file.", "cyan"))
            elif src == "2":
                aud = utils.choose_file("steg_outputs/audio") or utils.choose_file("steg_inputs/audio")
                if aud: audio_stego.extract_text_from_audio(aud)
                print(colored("\n[i] If the output starts with 'OBSCURA_FILE::<name>::<base64>', copy the base64 and decode to recover the file.", "cyan"))
            elif src == "3":
                vid = utils.choose_file("steg_outputs/video") or utils.choose_file("steg_inputs/video")
                if vid: video_stego.extract_text_from_video(vid)
                print(colored("\n[i] If the output starts with 'OBSCURA_FILE::<name>::<base64>', copy the base64 and decode to recover the file.", "cyan"))
            elif src == "0":
                pass
            else:
                print(colored("[!] Invalid option.", "red"))
        
        elif choice == "4":
            # GENERATE SAMPLES
            generate_samples()
            input(colored("\nPress Enter to return to menu...", "yellow"))

        elif choice == "3":
            print(colored("\nGoodbye! Stay obscure. 🕶️", "cyan")); sys.exit(0)
        else:
            print(colored("[!] Invalid option.", "red"))

        input(colored("\nPress Enter to continue...", "yellow"))
        clear(); print_static_banner()

if __name__ == "__main__":
    ensure_dirs()
    run_obscura()
