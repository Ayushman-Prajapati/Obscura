import os
import sys
from PIL import Image
from modules import image_stego

def create_test_jpeg(path):
    img = Image.new('RGB', (100, 100), color = 'blue')
    img.save(path, "JPEG")

def test_jpeg_stego():
    print("Testing JPEG Input -> PNG Output Stego...")
    inp = "test_img.jpg"
    # The tool should automatically change extension to .png
    # But since we are calling the module directly in this test, we need to simulate what obscura.py does
    # or just test that the module works if we give it a png output path from a jpg input.
    
    # Wait, the fix was in obscura.py (the UI layer). 
    # The module image_stego.py just takes an output path.
    # So to verify the fix in obscura.py, we'd need to run obscura.py, which is interactive.
    # However, we can verify that the module *works* when we do what obscura.py does:
    # take jpg input, give png output path.
    
    out = "test_img_stego.png" 
    create_test_jpeg(inp)
    
    secret = "Secret in JPEG source"
    image_stego.hide_text_in_image(inp, secret, out)
    
    if not os.path.exists(out):
        print("FAIL: Output PNG not created.")
        return

    # Capture stdout to check extraction
    from io import StringIO
    old_stdout = sys.stdout
    sys.stdout = mystdout = StringIO()
    
    image_stego.extract_text_from_image(out)
    
    sys.stdout = old_stdout
    output = mystdout.getvalue()
    
    if secret in output:
        print("PASS: JPEG -> PNG Stego")
    else:
        print(f"FAIL: JPEG -> PNG Stego. Output: {output}")
        
    # Cleanup
    if os.path.exists(inp): os.remove(inp)
    if os.path.exists(out): os.remove(out)

if __name__ == "__main__":
    test_jpeg_stego()
