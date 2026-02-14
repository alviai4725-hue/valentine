import os
from PIL import Image
from pillow_heif import register_heif_opener

register_heif_opener()

img_dir = os.path.join('assets', 'images')
files_to_convert = [
    ("After you.JPG", "after-you.jpg"),
    ("Gallery 1.JPG", "gallery-1.jpg"),
    ("Gallery 2.JPG", "gallery-2.jpg"),
    ("Gallery 3.jpg", "gallery-3.jpg"),
    ("Gallery 4.JPG", "gallery-4.jpg"),
    ("Gallery 5.heic", "gallery-5.jpg"),
    ("Gallery 6.JPG", "gallery-6.jpg"),
    ("Gallery 7.HEIC", "gallery-7.jpg"),
    ("Gallery 8.heic", "gallery-8.jpg"),
    ("Letter Image.heic", "letter-image.jpg")
]

for old_name, new_name in files_to_convert:
    input_path = os.path.join(img_dir, old_name)
    output_path = os.path.join(img_dir, new_name)
    
    if os.path.exists(input_path):
        print(f"Processing {old_name}...")
        try:
            image = Image.open(input_path)
            # Handle orientation if necessary, but convert to RGB first
            rgb_im = image.convert('RGB')
            rgb_im.save(output_path, 'JPEG', quality=85, optimize=True)
            print(f"Saved to {new_name}")
        except Exception as e:
            print(f"Failed to convert {old_name}: {e}")
    else:
        print(f"Skip: {old_name} not found")
