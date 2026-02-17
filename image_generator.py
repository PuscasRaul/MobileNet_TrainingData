import cv2 as cv
import os

root_dir = os.path.abspath("./Records")
image_dir = os.path.abspath("./images")
skip_count = 15
internal_count = 0

# Safety check: Create the images folder if it doesn't exist
if not os.path.exists(image_dir):
    os.makedirs(image_dir)

for root, subdirs, files in os.walk(root_dir):
    for filename in files:
        # CORRECT WAY: Join the current directory (root) with the filename
        file_path = os.path.join(root, filename)

        vid = cv.VideoCapture(file_path)

        # Verify the video actually opened
        if not vid.isOpened():
            print(f"Skipping: {filename} (Could not open file)")
            continue

        print(f"Processing: {filename}")
        count, success = 0, True

        while success:
            success, image = vid.read()

            if success:
                if internal_count == skip_count:
                    out_name = f"{filename}_frame_{count}.jpg"
                    save_path = os.path.join(image_dir, out_name)
                    cv.imwrite(save_path, image)
                    count += 1
                    internal_count = 0
                    continue
                internal_count += 1

        vid.release()

