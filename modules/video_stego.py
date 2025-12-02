import cv2
import numpy as np

def hide_text_in_video(video_path, text, output_path):
    text += "###END###"
    binary_text = ''.join(format(ord(c), '08b') for c in text)
    binary_index = 0
    
    cap = cv2.VideoCapture(video_path)
    # Get properties
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    
    fourcc = cv2.VideoWriter_fourcc(*'FFV1') 
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    print(f"[*] Input video: {width}x{height} @ {fps}fps ({total_frames} frames)")
    print("[*] Embedding text...")
    
    frame_count = 0
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        
        # Embed data if we still have bits left
        if binary_index < len(binary_text):
            # Flatten the frame to make it easier to iterate over pixels
            # frame is (height, width, 3)
            # We can modify it in place
            rows, cols, channels = frame.shape
            
            # Optimization: Only iterate as much as needed for this frame
            # But for simplicity and correctness with the previous logic, let's just iterate
            # A full frame has width*height*3 pixels. 
            # We can just flatten, modify, reshape.
            
            flat_frame = frame.reshape(-1)
            
            # Calculate how many bits we can fit in this frame
            # We only use LSB of each channel
            available_space = flat_frame.size
            
            bits_needed = len(binary_text) - binary_index
            bits_to_write = min(available_space, bits_needed)
            
            for i in range(bits_to_write):
                val = flat_frame[i]
                bit = int(binary_text[binary_index])
                flat_frame[i] = (val & 0xFE) | bit
                binary_index += 1
                
            frame = flat_frame.reshape(rows, cols, channels)
            
            if binary_index == len(binary_text):
                print(f"[+] Embedded all text at frame {frame_count}.")
        
        out.write(frame)
        frame_count += 1

    cap.release()
    out.release()
    print(f"[✓] Saved stego video to {output_path} ({frame_count} frames)")

def extract_text_from_video(video_path):
    cap = cv2.VideoCapture(video_path)
    
    binary_data = ""
    delimiter = "###END###"
    delimiter_bits = ''.join(format(ord(c), '08b') for c in delimiter)
    
    print("[*] Extracting text...")
    
    found = False
    decoded_message = ""
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        flat_frame = frame.reshape(-1)
        
        # Extract LSBs
        # This can be memory intensive if we just append to a huge string.
        # Let's process in chunks or just be careful.
        # For a short video, string appending is okay-ish, but let's try to be smarter.
        
        # Vectorized extraction is faster but let's stick to simple logic for now to ensure it matches the hider
        # Actually, let's just grab all LSBs from this frame
        
        # Optimization: (flat_frame & 1) returns an array of 0s and 1s
        lsb_array = flat_frame & 1
        
        # Convert to string is slow. 
        # Let's just accumulate bits and check for delimiter.
        
        for bit in lsb_array:
            binary_data += str(bit)
            
            # Check every byte (8 bits)
            if len(binary_data) >= 8 and len(binary_data) % 8 == 0:
                # Optimization: Only check the tail
                # But we need to convert the whole thing eventually.
                pass

        # To avoid OOM on long videos, we should try to decode on the fly
        # But the delimiter might span across frames.
        
        # Let's try to decode what we have so far
        while len(binary_data) >= 8:
            byte = binary_data[:8]
            char_code = int(byte, 2)
            char = chr(char_code)
            decoded_message += char
            binary_data = binary_data[8:]
            
            if decoded_message.endswith(delimiter):
                print(f"[+] Extracted text:\n{decoded_message[:-len(delimiter)]}")
                found = True
                break
        
        if found:
            break
    
    cap.release()
    if not found:
        print("[!] No valid data found or delimiter missing.")
