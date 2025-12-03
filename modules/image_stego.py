from PIL import Image
import os

def hide_text_in_image(image_path, text, output_path):
    img = Image.open(image_path)
    text += "###END###"
    binary_text = ''.join(format(ord(i), '08b') for i in text)
    
    # Check capacity
    width, height = img.size
    max_bits = width * height * 3
    if len(binary_text) > max_bits:
        print(f"[!] Text too long to hide in this image. Need {len(binary_text)} bits, have {max_bits}.")
        return

    data = iter(img.getdata())

    new_pixels = []
    for pixel in data:
        # Handle RGBA images by preserving alpha channel if present
        if len(pixel) == 4:
            r, g, b, a = pixel
        else:
            r, g, b = pixel
            a = None
            
        pixel_values = [r, g, b]
        
        for i in range(3):
            if binary_text:
                bit = int(binary_text[0])
                binary_text = binary_text[1:]
                pixel_values[i] = (pixel_values[i] & ~1) | bit
        
        if a is not None:
            new_pixels.append(tuple(pixel_values + [a]))
        else:
            new_pixels.append(tuple(pixel_values))
            
    img.putdata(new_pixels)
    img.save(output_path)
    print(f"[+] Hidden text saved as {output_path}")

def extract_text_from_image(image_path):
    img = Image.open(image_path)
    binary_data = ''
    
    # Support multiple delimiters from different steganography tools
    delimiters = [
        "###END###",           # Obscura default
        "\x00\x00\x00",        # Null bytes (common)
        "EOF",                 # Simple EOF marker
        "<<<END>>>",           # Alternative marker
        "---END---",           # Another alternative
    ]
    
    print("[*] Extracting text...")
    
    decoded_message = ""
    found = False
    found_delimiter = None
    
    for pixel in img.getdata():
        r, g, b = pixel[:3]
        for val in (r, g, b):
            binary_data += str(val & 1)
            
            if len(binary_data) >= 8:
                byte = binary_data[:8]
                char = chr(int(byte, 2))
                decoded_message += char
                binary_data = binary_data[8:]
                
                # Check all delimiters
                for delim in delimiters:
                    if decoded_message.endswith(delim):
                        found_delimiter = delim
                        found = True
                        break
                
                if found:
                    break
        if found:
            break
            
    if found:
        message = decoded_message[:-len(found_delimiter)]
        
        # Validate the extracted message to avoid false positives
        # Check if message has reasonable printable character ratio
        if len(message) > 0:
            printable_count = sum(1 for c in message if 32 <= ord(c) <= 126 or c in ['\n', '\t', '\r'])
            printable_pct = (printable_count / len(message) * 100)
            
            # If message is very short (< 10 chars) or has low printable ratio, it might be a false positive
            if len(message) < 3 and found_delimiter == "\x00\x00\x00":
                # Very short message with null delimiter - likely false positive
                found = False
            elif printable_pct < 30 and found_delimiter == "\x00\x00\x00":
                # Low printable ratio with null delimiter - likely false positive
                found = False
            else:
                print(f"[+] Extracted text:\n{message}")
        else:
            # Empty message
            found = False
            
    if not found:
        # Show preview of extracted data to help diagnose the issue
        print("[!] No valid delimiter found.")
        print("[*] Showing first 500 characters of extracted LSB data:")
        print("-" * 60)
        
        preview = decoded_message[:500]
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
            print("    1. No steganography data in this image")
            print("    2. Image was created with a different steganography tool")
            print("    3. Image was modified/re-saved after data was embedded")
            print("    4. Different extraction method required (e.g., steghide, outguess)")
        else:
            print("\n[*] Data appears to contain text, but uses an unknown delimiter.")
            print("    Try manually inspecting the preview above for the hidden message.")
