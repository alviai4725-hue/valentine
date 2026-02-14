import os
from PIL import Image

img_dir = os.path.join('assets', 'images')
# Trying clockwise rotation this time
files_to_rotate = [
    "gallery-4.jpg",
    "gallery-6.jpg"
]

for filename in files_to_rotate:
    file_path = os.path.join(img_dir, filename)
    if os.path.exists(file_path):
        print(f"Applying 90deg clockwise rotation to {filename}...")
        try:
            with Image.open(file_path) as img:
                # ROTATE_270 is 90 degrees clockwise
                rotated_img = img.transpose(Image.ROTATE_270)
                rotated_img.save(file_path, 'JPEG', quality=95)
                print(f"Successfully rotated {filename} clockwise")
        except Exception as e:
            print(f"Error rotating {filename}: {e}")
