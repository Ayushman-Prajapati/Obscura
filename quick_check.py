from PIL import Image

img_path = r'C:/Users/hp/.gemini/antigravity/brain/e134039e-1fe7-454b-8af1-574fea40e30f/uploaded_image_1764690977726.jpg'
img = Image.open(img_path)

print("Image Format:", img.format)
print("Image Mode:", img.mode)
print("Image Size:", img.size)
print()

if img.format == 'JPEG':
    print("*** PROBLEM IDENTIFIED ***")
    print("This is a JPEG image!")
    print("JPEG uses lossy compression that destroys LSB steganography data.")
    print()
    print("Explanation:")
    print("- When you hide data using LSB steganography, it modifies the least significant bits of pixels")
    print("- JPEG compression changes pixel values to reduce file size")
    print("- These changes destroy the hidden LSB data")
    print()
    print("Solution:")
    print("- You need the ORIGINAL image in a lossless format (PNG, BMP, TIFF)")
    print("- If someone hid data in this image, ask them for the PNG version")
    print("- JPEG is NOT suitable for LSB steganography")
    print()

# Extract first 50 characters
print("First 50 extracted characters (likely garbage due to JPEG):")
binary_data = ''
chars = []

for i, pixel in enumerate(img.getdata()):
    if len(chars) >= 50:
        break
    r, g, b = pixel[:3]
    for val in (r, g, b):
        binary_data += str(val & 1)
        if len(binary_data) >= 8:
            byte = binary_data[:8]
            char_code = int(byte, 2)
            binary_data = binary_data[8:]
            if 32 <= char_code <= 126:
                chars.append(chr(char_code))
            else:
                chars.append(f'[{char_code}]')
            if len(chars) >= 50:
                break

print(''.join(chars))
