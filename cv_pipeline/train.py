import os
import shutil
import torch
from ultralytics import YOLO

def main():
    print("=" * 60)
    print(" YOLOv8 Produce Defect Model Training Utility")
    print("=" * 60)
    
    # 1. Check Hardware Acceleration
    device = "cuda:0" if torch.cuda.is_available() else "cpu"
    print(f"[*] Detected PyTorch Device: {device.upper()}")
    if device == "cpu":
        print("[!] WARNING: CUDA (GPU) is not available. Training on CPU will be extremely slow.")
        print("    If you have an NVIDIA GPU, ensure CUDA Toolkit and cuDNN are installed correctly.")
        
    # 2. Check Dataset configuration file
    dataset_yaml = "dataset.yaml"
    if not os.path.exists(dataset_yaml):
        print(f"[!] ERROR: '{dataset_yaml}' configuration file not found in current directory.")
        print("    Please create a dataset.yaml mapping train/val directories and category names.")
        create_dataset_template()
        return

    # 3. Load base pre-trained model (YOLOv8 nano is optimal for mobile/web MVP speeds)
    model_name = "yolov8n.pt"
    print(f"[*] Initializing YOLOv8 base model: {model_name}")
    model = YOLO(model_name)

    # 4. Start fine-tuning training process
    epochs = 2
    imgsz = 640
    batch_size = 16
    
    print(f"[*] Beginning training for {epochs} epochs on image size {imgsz}...")
    try:
        results = model.train(
            data=dataset_yaml,
            epochs=epochs,
            imgsz=imgsz,
            batch=batch_size,
            device=device,
            workers=4,
            project="runs/detect",
            name="train_defects"
        )
        print("[+] Training completed successfully!")
        
        # 5. Automatically copy best weights to backend folder
        detect_dir = "runs/detect"
        best_pt_paths = []
        for root, dirs, files in os.walk(detect_dir):
            for file in files:
                if file == "best.pt":
                    best_pt_paths.append(os.path.join(root, file))
                    
        if best_pt_paths:
            # Sort by modification time to get the most recent weights
            best_pt_paths.sort(key=os.path.getmtime)
            src_weights = best_pt_paths[-1]
            dest_weights = "../backend/best.pt"
            print(f"[*] Copying trained weights '{src_weights}' to backend root...")
            os.makedirs(os.path.dirname(dest_weights), exist_ok=True)
            shutil.copy(src_weights, dest_weights)
            print("[+] Done! Backend cv_service will now load your trained model.")
        else:
            print(f"[!] Warning: Could not locate best weights file under '{detect_dir}'")
            
    except Exception as e:
        print(f"[!] Training failed: {e}")

def create_dataset_template():
    template_content = """# Dataset configuration template for Organic Produce defect detection
# Prepare folders under a root 'dataset/' directory:
# dataset/
#  ├── images/ (train/val)
#  └── labels/ (train/val) - containing YOLO format txt annotations

path: ./dataset  # dataset root dir (relative or absolute)
train: images/train  # train images (relative to path)
val: images/val      # val images (relative to path)

# Classes / Categories mapping
names:
  0: healthy
  1: bruise
  2: mold
  3: rot
  4: pest_damage
"""
    with open("dataset.yaml", "w") as f:
        f.write(template_content)
    print("[+] Created dataset.yaml template. Prepare your dataset folders and update paths.")

if __name__ == "__main__":
    main()
