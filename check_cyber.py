from PIL import Image

# Check the Cyber Hygine encoded image
img_path = r'steg_outputs\images\Cyber Hygine (encoded).png'
img = Image.open(img_path)

print(f"Analyzing: {img_path}")
print(f"Format: {img.format}, Mode: {img.mode}, Size: {img.size}")
print()

# Extract first 2000 characters
binary_data = ''
decoded = ""

for pixel in img.getdata():
    r, g, b = pixel[:3]
    for val in (r, g, b):
        binary_data += str(val & 1)
        
        if len(binary_data) >= 8:
            byte = binary_data[:8]
            decoded += chr(int(byte, 2))
            binary_data = binary_data[8:]
            
            if len(decoded) >= 2000:
                break
    if len(decoded) >= 2000:
        break

# Look for delimiters
delimiters = ["###END###", "OBSCURA_FILE::", "\x00\x00\x00", "EOF", "END"]

print("Searching for delimiters in first 2000 characters...")
for delim in delimiters:
    if delim in decoded:
        idx = decoded.index(delim)
        print(f"\nFOUND: {repr(delim)} at position {idx}")
        print(f"\nExtracted message:")
        print("=" * 60)
        message = decoded[:idx]
        # Show with escaped special chars
        for char in message:
            if 32 <= ord(char) <= 126 or char in ['\n', '\t']:
                print(char, end='')
            else:
                print(f'[{ord(char)}]', end='')
        print()
        print("=" * 60)
        break
else:
    print("\nNo delimiter found. Showing first 500 chars:")
    print("=" * 60)
    for i, char in enumerate(decoded[:500]):
        if 32 <= ord(char) <= 126:
            print(char, end='')
        elif char == '\n':
            print('\\n', end='')
        elif char == '\t':
            print('\\t', end='')
        elif char == '\0':
            print('\\0', end='')
        else:
            print(f'[{ord(char)}]', end='')
    print()
    print("=" * 60)
    
    # Character stats
    printable = sum(1 for c in decoded[:500] if 32 <= ord(c) <= 126)
    print(f"\nPrintable chars: {printable}/500 ({100*printable/500:.1f}%)")
