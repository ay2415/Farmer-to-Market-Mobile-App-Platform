import os
import shutil
import kagglehub

def main():
    print("=" * 60)
    print(" Downloading Vegetable Dataset using kagglehub")
    print("=" * 60)
    
    # 1. Set environment variables for authentication
    token = "KGAT_0bcb21728e6cebcad66af7e8e75c1757"
    os.environ["KAGGLE_API_TOKEN"] = token
    
    # Also write to ~/.kaggle/access_token
    home = os.path.expanduser("~")
    kaggle_conf_dir = os.path.join(home, ".kaggle")
    os.makedirs(kaggle_conf_dir, exist_ok=True)
    with open(os.path.join(kaggle_conf_dir, "access_token"), "w", encoding="utf-8") as f:
        f.write(token.strip())
        
    dataset_slug = "kapturov/vegetable-object-detection-dataset-yolo-format"
    print(f"[*] Downloading dataset slug: {dataset_slug}")
    
    try:
        # Download files via official kagglehub
        download_path = kagglehub.dataset_download(dataset_slug)
        print(f"[+] Download completed! Cache location: {download_path}")
        
        # Define local target folder
        dest_folder = "dataset"
        
        # Clear existing synthetic dataset folders
        if os.path.exists(dest_folder):
            print(f"[*] Clearing existing files in {dest_folder}...")
            shutil.rmtree(dest_folder)
            
        os.makedirs(dest_folder, exist_ok=True)
        
        # Copy files from cache to cv_pipeline/dataset/
        print(f"[*] Copying files from {download_path} to local {dest_folder}...")
        for item in os.listdir(download_path):
            src_item = os.path.join(download_path, item)
            dst_item = os.path.join(dest_folder, item)
            
            if os.path.isdir(src_item):
                shutil.copytree(src_item, dst_item)
            else:
                shutil.copy2(src_item, dst_item)
                
        print("[+] Copy complete! Local dataset folder populated.")
        
        # Let's inspect the files in dataset folder
        print("[*] Local files list:")
        for name in os.listdir(dest_folder):
            print(f"  - {name}")
            
    except Exception as e:
        print(f"[!] Error: {e}")

if __name__ == "__main__":
    main()
