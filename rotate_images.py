import os
from PIL import Image

img_dir = os.path.join('assets', 'images')
# Identify images that need 90-degree counter-clockwise rotation to become portrait 
# (Common for horizontal images that should be vertical)
# Using 90 deg clockwise (ROTATE_270) or counter-clockwise (ROTATE_90)
# We will rotate 90 degrees counter-clockwise (ROTATE_90) which is standard for fix
files_to_rotate = [
    "gallery-4.jpg",
    "letter-image.jpg",
    "after-you.jpg",
    "gallery-6.jpg"
]

for filename in files_to_rotate:
    file_path = os.path.join(img_dir, filename)
    if os.path.exists(file_path):
        print(f"Rotating {filename}...")
        try:
            with Image.open(file_path) as img:
                # Rotate 90 degrees counter-clockwise
                rotated_img = img.transpose(Image.ROTATE_90)
                rotated_img.save(file_path, 'JPEG', quality=90)
                print(f"Successfully rotated {filename}")
        except Exception as e:
            print(f"Error rotating {filename}: {e}")
    else:
        print(f"File {filename} not found.")
