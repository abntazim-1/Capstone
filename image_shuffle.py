import os
import random

folder_path = r"G:\AlzQuantum_QCNN\AlzQuantum\Sampled_image\NonDemented"

# Get all image files
images = [f for f in os.listdir(folder_path) if f.lower().endswith((".jpg", ".png", ".jpeg"))]

# Shuffle the list
random.shuffle(images)

# Rename images with a new random order
for idx, img in enumerate(images):
    old_path = os.path.join(folder_path, img)
    new_path = os.path.join(folder_path, f"image_{idx+10000}.jpg")  # rename as image_1, image_2...
    os.rename(old_path, new_path)

print("Images shuffled and renamed successfully!")
