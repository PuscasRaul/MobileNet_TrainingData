#!/usr/bin/env python3
import cv2 as cv
import os
from pathlib import Path

clicked_points = [] # clicked points array for cv.rectangle coordinates
def mouse_callback(event, x, y, flags, param) -> None:
    if event == cv.EVENT_LBUTTONDOWN:
        if len(param) < 2:
            print(x, y)
            param.append((x, y))

def generate_xml(coordinates, filename) -> None:
    filename_only = os.path.basename(filename)
    folder_name = os.path.dirname(file_path)
    if 'crosswalk' in file_path:
       annotation = 'crosswalk'
    elif 'stop_sign' in file_path:
        annotation = 'stop_sign'
    else:
        annotation = 'semaphore'
    xml_file = Path(filename).with_suffix('.xml')
    message = f''' <annotation>
    <folder>stop_signs</folder>
    <filename>{filename_only}</filename>
    <path>{folder_name}</path>
    <source>
        <database>Unknown</database>
    </source>
    <size>
        <width>320</width>
        <height>320</height>
        <depth>3</depth>
    </size>
    <segmented>0</segmented>
    <object>
        <name>{annotation}</name>
        <pose>Unspecified</pose>
        <truncated>0</truncated>
        <difficult>0</difficult>
        <bndbox>
            <xmin>{coordinates[0]}</xmin>
            <ymin>{coordinates[1]}</ymin>
            <xmax>{coordinates[2]}</xmax>
            <ymax>{coordinates[3]}</ymax>
        </bndbox>
    </object>
</annotation>
    '''

    with open(xml_file, 'w') as f:
        f.write(message)
        f.close()

width = 540
height = 540

cv.namedWindow('image', cv.WINDOW_NORMAL)
cv.resizeWindow('image', width, height)
cv.setMouseCallback('image', mouse_callback, clicked_points)

root_dir = os.path.abspath("./selected/")

if not os.path.exists(root_dir):
    os.makedirs(root_dir)

for root, subdirs, files in os.walk(root_dir):
    for subdir in subdirs:
        print(f'subdirectory: {subdir}')

    for filename in files:
        file_path = os.path.join(root, filename)
        image = cv.imread(file_path)
        clicked_points.clear()
        display_image = image.copy() # just for display purposes

        while len(clicked_points) < 2:
            for point in clicked_points:
                cv.circle(display_image, point, 5, (0, 0, 255), -1)
            cv.imshow('image', display_image)
            key = cv.waitKey(1) & 0xFF

            if key == ord('q'):
                cv.destroyAllWindows()
                exit()

        p1, p2 = clicked_points
        cv.rectangle(display_image, p1, p2, (0, 255, 0), 3)
        cv.imshow('bb_image', display_image)
        coordinates = [p1[0], p1[1], p2[0], p2[1]]
        generate_xml(coordinates, file_path)
        cv.waitKey(5000)
