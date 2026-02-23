# requires: pip install Pillow
from PIL import Image, ImageFilter

def apply_blur(image_path):
    print(f"Applying blur to {image_path}... (Simulation)")

if __name__ == '__main__':
    apply_blur('sample.jpg')
