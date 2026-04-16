import xml.etree.ElementTree as ET
import os
import shutil

IMG_W = 1280
IMG_H = 720

os.makedirs('dataset/images', exist_ok=True)
os.makedirs('dataset/labels', exist_ok=True)

converted = 0
skipped = 0

for root_dir, dirs, files in os.walk('PKLot/PKLot'):
    for file in files:
        if not file.endswith('.xml'):
            continue
        xml_path = os.path.join(root_dir, file)
        img_path = xml_path.replace('.xml', '.jpg')
        if not os.path.exists(img_path):
            skipped += 1
            continue
        tree = ET.parse(xml_path)
        root = tree.getroot()
        base_name = file.replace('.xml', '')
        with open(f'dataset/labels/{base_name}.txt', 'w') as lf:
            for space in root.findall('space'):
                if space.get('occupied') is None:
                    continue
                occupied = int(space.get('occupied'))
                center = space.find('rotatedRect/center')
                size = space.find('rotatedRect/size')
                if center is None or size is None:
                    continue
                cx = float(center.get('x')) / IMG_W
                cy = float(center.get('y')) / IMG_H
                w  = float(size.get('w'))  / IMG_W
                h  = float(size.get('h'))  / IMG_H
                lf.write(f'{occupied} {cx:.6f} {cy:.6f} {w:.6f} {h:.6f}\n')
        shutil.copy(img_path, f'dataset/images/{base_name}.jpg')
        converted += 1

print(f'Done! Converted: {converted}, Skipped: {skipped}')
