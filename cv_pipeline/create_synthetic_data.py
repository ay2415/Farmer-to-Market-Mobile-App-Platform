import os
import cv2
import numpy as np
import random

def create_synthetic_dataset():
    print("=" * 60)
    print(" Creating Synthetic Vegetable Dataset for YOLOv8 Training")
    print("=" * 60)
    
    # 1. Setup Directories
    base_dir = "dataset"
    subdirs = [
        "images/train",
        "images/val",
        "labels/train",
        "labels/val"
    ]
    
    for s in subdirs:
        os.makedirs(os.path.join(base_dir, s), exist_ok=True)
        
    print("[*] Created dataset directory structures.")

    # 2. Define classes
    # 0: healthy tomato (red)
    # 1: defective tomato (red with brown spots)
    # 2: healthy lettuce (green)
    # 3: defective lettuce (green with brown rot)
    
    # Number of images to generate
    num_train = 15
    num_val = 5

    def generate_image_and_labels(filename_prefix, index, split):
        # Create a clean white or dark grey background canvas (640x640)
        img = np.ones((640, 640, 3), dtype=np.uint8) * 40 # Dark gray background
        
        # Decide crop type
        crop_type = random.choice(["tomato", "lettuce"])
        has_defect = random.choice([True, False])
        
        # Draw the produce
        center_x = random.randint(250, 390)
        center_y = random.randint(250, 390)
        radius = random.randint(80, 150)
        
        if crop_type == "tomato":
            # Red color in BGR
            cv2.circle(img, (center_x, center_y), radius, (0, 0, 220), -1)
            # Add stem
            cv2.line(img, (center_x, center_y - radius), (center_x + 10, center_y - radius - 30), (0, 150, 0), 8)
            base_class = 0 if not has_defect else 1
        else:
            # Green color in BGR (Lettuce)
            cv2.circle(img, (center_x, center_y), radius, (0, 190, 0), -1)
            # Draw simple leaf patterns
            cv2.circle(img, (center_x - 30, center_y - 20), radius - 20, (0, 210, 0), 2)
            cv2.circle(img, (center_x + 30, center_y + 20), radius - 20, (0, 210, 0), 2)
            base_class = 2 if not has_defect else 3
            
        # Draw defects (brown spots) if applicable
        if has_defect:
            for _ in range(random.randint(1, 3)):
                spot_x = center_x + random.randint(-radius//2, radius//2)
                spot_y = center_y + random.randint(-radius//2, radius//2)
                spot_r = random.randint(8, 20)
                # Brown color in BGR
                cv2.circle(img, (spot_x, spot_y), spot_r, (20, 50, 100), -1)
                
        # Save image file
        img_name = f"{filename_prefix}_{index}.jpg"
        img_path = os.path.join(base_dir, "images", split, img_name)
        cv2.imwrite(img_path, img)
        
        # Calculate YOLO normalized coordinates
        # YOLO labels format: class_id x_center y_center width height (all normalized to 0.0 - 1.0)
        x_norm = center_x / 640.0
        y_norm = center_y / 640.0
        w_norm = (radius * 2) / 640.0
        h_norm = (radius * 2) / 640.0
        
        # Save label file
        lbl_name = f"{filename_prefix}_{index}.txt"
        lbl_path = os.path.join(base_dir, "labels", split, lbl_name)
        with open(lbl_path, "w") as f:
            f.write(f"{base_class} {x_norm:.6f} {y_norm:.6f} {w_norm:.6f} {h_norm:.6f}\n")

    # Generate Train split
    print("[*] Generating training images...")
    for i in range(num_train):
        generate_image_and_labels("train_crop", i, "train")
        
    # Generate Val split
    print("[*] Generating validation images...")
    for i in range(num_val):
        generate_image_and_labels("val_crop", i, "val")
        
    # 3. Create dataset.yaml
    yaml_content = """path: ./dataset
train: images/train
val: images/val

names:
  0: healthy_tomato
  1: defective_tomato
  2: healthy_lettuce
  3: defective_lettuce
"""
    with open("dataset.yaml", "w") as f:
        f.write(yaml_content)
        
    print("[+] Dataset template created!")
    print(f"    - Generated {num_train} training vegetable images.")
    print(f"    - Generated {num_val} validation vegetable images.")
    print("    - dataset.yaml configured.")
    print("\n[+] To start YOLOv8 training on this dataset, run: python train.py")

if __name__ == "__main__":
    create_synthetic_dataset()
