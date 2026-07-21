import os
import subprocess
import shutil

def main():
    print("=" * 60)
    print(" Kaggle Legacy Credentials Dataset Downloader")
    print("=" * 60)
    
    # Check local workspace paths first to make it easy for the user
    current_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(current_dir)
    
    local_kaggle_json = os.path.join(current_dir, "kaggle.json")
    parent_kaggle_json = os.path.join(parent_dir, "kaggle.json")
    home_dir = os.path.expanduser("~")
    home_kaggle_json = os.path.join(home_dir, ".kaggle", "kaggle.json")
    
    if os.path.exists(parent_kaggle_json):
        print(f"[+] Found 'kaggle.json' in project root: {parent_kaggle_json}")
        os.environ["KAGGLE_CONFIG_DIR"] = parent_dir
    elif os.path.exists(local_kaggle_json):
        print(f"[+] Found 'kaggle.json' in cv_pipeline: {local_kaggle_json}")
        os.environ["KAGGLE_CONFIG_DIR"] = current_dir
    elif os.path.exists(home_kaggle_json):
        print(f"[+] Found 'kaggle.json' in home .kaggle folder: {home_kaggle_json}")
        os.environ["KAGGLE_CONFIG_DIR"] = os.path.join(home_dir, ".kaggle")
    else:
        print("[!] ERROR: 'kaggle.json' not found.")
        print("    Please place the downloaded 'kaggle.json' in the project root folder.")
        return

    # We use a public, pre-formatted vegetable dataset: denuwanwijesinghe/vegetable-object-detection
    dataset_name = "denuwanwijesinghe/vegetable-object-detection"
    dest_folder = os.path.join(current_dir, "dataset")

    print(f"[*] Downloading dataset: '{dataset_name}'...")
    try:
        # Clear existing folder
        if os.path.exists(dest_folder):
            shutil.rmtree(dest_folder)
            
        cmd = f'kaggle datasets download -d {dataset_name} --unzip -p "{dest_folder}"'
        print(f"[*] Running command: {cmd}")
        subprocess.check_call(cmd, shell=True)
        print(f"[+] Success! Dataset downloaded and extracted successfully to {dest_folder}")
        
        # Verify the structure
        print("[*] Local files list in dataset folder:")
        for item in os.listdir(dest_folder):
            print(f"  - {item}")
            
    except Exception as e:
        print(f"[!] Download failed: {e}")

if __name__ == "__main__":
    main()
