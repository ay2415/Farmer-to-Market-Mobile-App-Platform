import os
import urllib.request
import shutil

def download_yolov8n():
    url = "https://github.com/ultralytics/assets/releases/download/v8.1.0/yolov8n.pt"
    dest_pt = "yolov8n.pt"
    backend_dest = "backend/best.pt"
    
    print("=" * 60)
    print(" Downloading YOLOv8n (Small/Nano Model Weights)")
    print("=" * 60)
    
    print(f"[*] Fetching base model weights from: {url}")
    try:
        # Download the file
        urllib.request.urlretrieve(url, dest_pt)
        print("[+] Download complete! Saved to:", dest_pt)
        
        # Copy to backend/best.pt
        print(f"[*] Copying weights to: {backend_dest}")
        os.makedirs(os.path.dirname(backend_dest), exist_ok=True)
        shutil.copy(dest_pt, backend_dest)
        print("[+] Success! YOLOv8 model deployed to backend.")
        
    except Exception as e:
        print(f"[!] Error downloading model weights: {e}")

if __name__ == "__main__":
    download_yolov8n()
