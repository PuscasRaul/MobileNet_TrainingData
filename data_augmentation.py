#!/usr/bin/env python3
import cv2 as cv
import os
import numpy as np
from pathlib import Path
import tensorflow as tf

class DataAugmentation(object):
    @staticmethod
    def flip(dir_name, axis) -> None:
        '''
        Will write alongisde all of the images in dir_name,
        a flipped representation of the image, either vertically
        or horizontally

        :param dir_name: directory to extract images from
        :param axis: flip axis(0-> vertical, 1-> horizontal)
        '''
        root_dir = os.path.abspath(dir_name)
        if not os.path.exists(root_dir):
            return False

        for root, subdirs, files in os.walk(root_dir):
            for file in files:
                file = file.lower()
                cond = file.endswith(".jpg") or file.endswith(".png")
                if not cond:
                    continue

                if "_flipped" in file:
                    continue

                filename = os.path.join(root, file)
                image = cv.imread(filename)
                if image is None:
                    print(f'Error loading image at :{filename}')
                    continue

                flipped_image = cv.flip(image, axis)
                new_name = f'{Path(file).stem()}_flipped.jpg'
                flipped_path = Path.joinpath(root, new_name)
                cv.imwrite(flipped_path, flipped_image)

    @staticmethod
    def color_jitter(dir_name) -> None:
        '''
        Will introduce random saturation and color variance
        On all images inside dir_name
        All of the images will be rewritten inside the said
        directory
        :param dir_name: directory name
        '''
        root_dir = os.path.abspath(dir_name)
        if not os.path.exists(root_dir):
            print('Directory not found')
            return False

        for root, subdirs, files in os.walk(root_dir):
            for file in files:
                file = file.lower()
                cond = file.endswith(".jpg") or file.endswith(".png")
                if not cond:
                    continue

                if "_jitter" in file:
                    continue

                filename = os.path.join(root, file)
                image = cv.imread(filename)
                if image is None:
                    print(f'Error loading image at: {filename}')
                    continue

                hsv = cv.cvtColor(image, cv.COLOR_BGR2HSV)
                h, s, v = cv.split(hsv)

                sat_shift = np.random.randint(-30, 30)
                s = cv.add(s, sat_shift)

                val_shift = np.random.randint(-30, 30)
                v = cv.add(v, val_shift)

                final_hsv = cv.merge((h, s, v))
                jittered_img = cv.cvtColor(final_hsv, cv.COLOR_HSV2BGR)

                contrast = np.random.uniform(0.7, 1.3)
                jittered_img = cv.convertScaleAbs(jittered_img, alpha=contrast, beta= 0)

                new_name = f'{Path(file).stem}_jitter.jpg'
                new_path = os.path.join(root, new_name)
                cv.imwrite(new_path, jittered_img)

if __name__ == "__main__":
    # DataAugmentation.color_jitter("./selected")
    print(DataAugmentation.flip.__doc__)
    _URL = "https://storage.googleapis.com/download.tensorflow.org/example_images/flower_photos.tgz"
    zip_file = tf.keras.utils.get_file(origin=_URL,
                                    fname="flower_photos.tgz",
                                    extract=True)

    flowers_dir = os.path.join(os.path.dirname(zip_file), 'flower_photos')
