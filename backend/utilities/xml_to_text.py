import os
import xml.etree.ElementTree as ET

# Define paths
VOC_DIR = "D:/PracticeProgram/object_detection_project/dataset/VOC2012"
ANNOTATIONS_DIR = os.path.join(VOC_DIR, "test/annotations")
LABELS_DIR = os.path.join(VOC_DIR, "test/labels")

# Create labels directory if it doesn't exist
os.makedirs(LABELS_DIR, exist_ok=True)

# Class names (must match VOC.yaml)
classes = ["aeroplane", "bicycle", "bird", "boat", "bottle", "bus", "car", "cat", "chair",
           "cow", "diningtable", "dog", "horse", "motorbike", "person", "pottedplant",
           "sheep", "sofa", "train", "tvmonitor"]

# Convert XML to TXT
for file in os.listdir(ANNOTATIONS_DIR):
    if not file.endswith(".xml"):
        continue
    tree = ET.parse(os.path.join(ANNOTATIONS_DIR, file))
    root = tree.getroot()
    img_width = int(root.find("size/width").text)
    img_height = int(root.find("size/height").text)

    label_file = os.path.join(LABELS_DIR, file.replace(".xml", ".txt"))
    with open(label_file, "w") as f:
        for obj in root.findall("object"):
            class_name = obj.find("name").text
            if class_name not in classes:
                continue
            class_id = classes.index(class_name)
            bbox = obj.find("bndbox")
            xmin = int(bbox.find("xmin").text) / img_width
            ymin = int(bbox.find("ymin").text) / img_height
            xmax = int(bbox.find("xmax").text) / img_width
            ymax = int(bbox.find("ymax").text) / img_height

            # Convert to YOLO format (x_center, y_center, width, height)
            x_center = (xmin + xmax) / 2
            y_center = (ymin + ymax) / 2
            width = xmax - xmin
            height = ymax - ymin

            f.write(f"{class_id} {x_center:.6f} {y_center:.6f} {width:.6f} {height:.6f}\n")

print("✅ Conversion completed! Check 'train/labels' folder.")
