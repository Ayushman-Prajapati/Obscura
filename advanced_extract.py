from PIL import Image
import sys

def advanced_extract(image_path, max_chars=500):
    """
    Advanced extraction that tries multiple delimiters and shows raw data.
    """
    img = Image.open(image_path)
    
    print(f"="*70)
    print(f"ADVANCED STEGANOGRAPHY EXTRACTION")
    print(f"="*70)
    print(f"Image: {image_path}")
    print(f"Format: {img.format}")
    print(f"Mode: {img.mode}")
    print(f"Size: {img.size}")
    print()
    
    # Extract LSB data
    binary_data = ''
    decoded_message = ""
    
    print("[*] Extracting LSB data...")
    
    for pixel in img.getdata():
        r, g, b = pixel[:3]
        for val in (r, g, b):
            binary_data += str(val & 1)
            
            if len(binary_data) >= 8:
                byte = binary_data[:8]
                char_code = int(byte, 2)
                decoded_message += chr(char_code)
                binary_data = binary_data[8:]
                
                if len(decoded_message) >= max_chars:
                    break
        if len(decoded_message) >= max_chars:
            break
    
    # Show first N characters with special chars visible
    print(f"\n[*] First {max_chars} extracted characters (with special chars shown):")
    print("-" * 70)
    display = ""
    for char in decoded_message:
        if 32 <= ord(char) <= 126:  # Printable ASCII
            display += char
        elif char == '\n':
            display += '\\n'
        elif char == '\r':
            display += '\\r'
        elif char == '\t':
            display += '\\t'
        elif char == '\0':
            display += '\\0'
        else:
            display += f'[{ord(char)}]'
    print(display)
    print("-" * 70)
    
    # Check for various delimiters
    delimiters = [
        "###END###",
        "OBSCURA_FILE::",
        "EOF",
        "\x00\x00\x00",
        "<<<END>>>",
        "---END---",
        "END",
        "\n\n\n"
    ]
    
    print(f"\n[*] Checking for known delimiters...")
    for delim in delimiters:
        if delim in decoded_message:
            idx = decoded_message.index(delim)
            print(f"    [+] FOUND: {repr(delim)} at position {idx}")
            print(f"\n[+] Extracted message:")
            print("=" * 70)
            print(decoded_message[:idx])
            print("=" * 70)
            return
    
    print(f"    [!] No known delimiters found in first {max_chars} characters")
    
    # Check if it looks like base64
    if "OBSCURA_FILE" in decoded_message.upper():
        print(f"\n[*] Possible OBSCURA_FILE format detected!")
        print(f"    Looking for full header...")
    
    # Show character distribution
    print(f"\n[*] Character Analysis:")
    printable = sum(1 for c in decoded_message if 32 <= ord(c) <= 126)
    non_printable = len(decoded_message) - printable
    print(f"    Printable: {printable}/{len(decoded_message)} ({100*printable/len(decoded_message):.1f}%)")
    print(f"    Non-printable: {non_printable}/{len(decoded_message)} ({100*non_printable/len(decoded_message):.1f}%)")
    
    if printable < len(decoded_message) * 0.5:
        print(f"\n[!] WARNING: Less than 50% printable characters!")
        print(f"    This suggests:")
        print(f"    1. No data was hidden in this image")
        print(f"    2. Different steganography method was used")
        print(f"    3. Image was modified after data was embedded")
    
    print(f"\n" + "="*70)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        advanced_extract(sys.argv[1], max_chars=1000)
    else:
        print("Usage: python advanced_extract.py <image_path>")
