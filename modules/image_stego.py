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
    delimiter = "###END###"
    
    print("[*] Extracting text...")
    
    decoded_message = ""
    found = False
    
    for pixel in img.getdata():
        r, g, b = pixel[:3]
        for val in (r, g, b):
            binary_data += str(val & 1)
            
            if len(binary_data) >= 8:
                byte = binary_data[:8]
                char = chr(int(byte, 2))
                decoded_message += char
                binary_data = binary_data[8:]
                
                if decoded_message.endswith(delimiter):
                    print(f"[+] Extracted text:\n{decoded_message[:-len(delimiter)]}")
                    found = True
                    break
        if found:
            break
            
    if not found:
        print("[!] No valid data found or delimiter missing.")
