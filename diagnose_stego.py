from PIL import Image
import os

def diagnose_steganography(image_path):
    """
    Diagnose why steganography extraction might be failing.
    """
    print("="*60)
    print("STEGANOGRAPHY DIAGNOSTIC TOOL")
    print("="*60)
    
    if not os.path.exists(image_path):
        print(f"[!] Error: File not found: {image_path}")
        return
    
    img = Image.open(image_path)
    
    print(f"\n[*] Image Information:")
    print(f"    Format: {img.format}")
    print(f"    Mode: {img.mode}")
    print(f"    Size: {img.size[0]} x {img.size[1]} pixels")
    print(f"    Total pixels: {img.size[0] * img.size[1]:,}")
    
    # Check if it's JPEG
    if img.format == 'JPEG':
        print(f"\n[!] WARNING: This is a JPEG image!")
        print(f"    JPEG uses lossy compression which destroys LSB steganography.")
        print(f"    The hidden data was likely corrupted when saved as JPEG.")
        print(f"\n[*] Explanation:")
        print(f"    - LSB steganography hides data in the least significant bits")
        print(f"    - JPEG compression modifies pixel values to reduce file size")
        print(f"    - This modification destroys the hidden LSB data")
        print(f"\n[*] Solution:")
        print(f"    - The original image with hidden data must be in a lossless format")
        print(f"    - Supported formats: PNG, BMP, TIFF")
        print(f"    - If someone hid data in this image, they should have saved it as PNG")
    
    # Try to extract and show first few decoded characters
    print(f"\n[*] Attempting to extract LSB data (first 100 characters)...")
    binary_data = ''
    decoded_chars = []
    
    for i, pixel in enumerate(img.getdata()):
        if i > 1000:  # Only check first 1000 pixels
            break
        r, g, b = pixel[:3]
        for val in (r, g, b):
            binary_data += str(val & 1)
            
            if len(binary_data) >= 8:
                byte = binary_data[:8]
                char_code = int(byte, 2)
                binary_data = binary_data[8:]
                
                # Check if it's a printable character or common control char
                if 32 <= char_code <= 126 or char_code in [9, 10, 13]:
                    decoded_chars.append(chr(char_code))
                else:
                    decoded_chars.append(f'[{char_code}]')
                
                if len(decoded_chars) >= 100:
                    break
        if len(decoded_chars) >= 100:
            break
    
    print(f"\n[*] First 100 extracted characters (may be garbage if JPEG):")
    print(f"    {''.join(decoded_chars)}")
    
    # Check for common delimiters
    full_extract = ''.join(decoded_chars)
    delimiters = ["###END###", "EOF", "\x00\x00\x00", "END"]
    
    print(f"\n[*] Checking for common delimiters...")
    found_delimiter = False
    for delim in delimiters:
        if delim in full_extract:
            print(f"    [+] Found delimiter: {repr(delim)}")
            found_delimiter = True
    
    if not found_delimiter:
        print(f"    [!] No common delimiters found in first 100 chars")
    
    print("\n" + "="*60)
    print("DIAGNOSIS COMPLETE")
    print("="*60)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        diagnose_steganography(sys.argv[1])
    else:
        print("Usage: python diagnose_stego.py <image_path>")
