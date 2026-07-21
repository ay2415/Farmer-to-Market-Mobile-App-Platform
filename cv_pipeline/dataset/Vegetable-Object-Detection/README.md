# Vegetable Object Detection Dataset (YOLO Format)

## Overview

This dataset contains manually annotated images of four common vegetables for object detection tasks using the YOLO annotation format. The dataset is organized according to the standard Ultralytics YOLO directory structure and is ready to use with YOLOv8, YOLOv9, YOLOv10, and YOLOv11.

The images were captured under controlled conditions to support the development and evaluation of computer vision models for agricultural and smart farming applications.

---

## Dataset Collection

The dataset was collected using the following hardware:

* **Raspberry Pi 5**
* **Raspberry Pi Camera Module (Pi Camera)**

Images were captured under **controlled lighting conditions** to minimize illumination variations and improve annotation consistency. The camera was positioned to obtain clear views of the vegetables while maintaining a consistent acquisition setup throughout the data collection process.

The dataset was manually annotated using the **YOLO object detection format**.

---

## Classes

The dataset contains the following object classes:

| Class ID | Class Name |
| -------- | ---------- |
| 0        | Carrot     |
| 1        | Onion      |
| 2        | Potato     |
| 3        | Tomato     |

---

## Dataset Structure

```text
dataset/
├── train/
│   ├── images/
│   └── labels/
├── valid/
│   ├── images/
│   └── labels/
├── test/
│   ├── images/
│   └── labels/
├── classes.txt
├── data.yaml
└── README.md
```

---

## Dataset Statistics

* **Total Images:** 348
* **Training Images:** 244 (70%)
* **Validation Images:** 70 (20%)
* **Testing Images:** 34 (10%)

Each image has a corresponding annotation file, and the dataset has been verified to ensure:

* No missing images
* No missing labels
* No duplicate filenames

---

## Annotation Format

Annotations follow the standard YOLO object detection format.

Each image has a corresponding `.txt` annotation file.

Each annotation consists of:

```text
<class_id> <x_center> <y_center> <width> <height>
```

where:

* `class_id` — Zero-indexed class identifier
* `x_center` — Normalized x-coordinate of the bounding box center
* `y_center` — Normalized y-coordinate of the bounding box center
* `width` — Normalized bounding box width
* `height` — Normalized bounding box height

All coordinates are normalized to the image dimensions and range from **0.0** to **1.0**.

---

## Usage

The dataset is compatible with Ultralytics YOLO.

Example training command:

```bash
yolo detect train \
    model=yolo11n.pt \
    data=data.yaml \
    epochs=100 \
    imgsz=640
```

---

## Applications

This dataset can be used for:

* Vegetable detection
* Smart agriculture
* Precision farming
* Embedded AI
* Edge AI on Raspberry Pi
* Agricultural robotics
* Computer vision education
* Object detection research

---

## Citation

If you use this dataset in your research or projects, please consider citing or acknowledging the dataset creators.

---

## License


