import os
import subprocess
import sys

def main():
    print("=" * 60)
    print(" Deploying Kaggle API Token and Downloading Real Produce Dataset")
    print("=" * 60)
    
    # 1. Write the Kaggle Access Token from user screenshot
    home_dir = os.path.expanduser("~")
    kaggle_dir = os.path.join(home_dir, ".kaggle")
    os.makedirs(kaggle_dir, exist_ok=True)
    
    access_token_file = os.path.join(kaggle_dir, "access_token")
    token_str = "KGAT_0bcb21728e6cebcad66af7e8e75c1757"
    
    print(f"[*] Writing Kaggle access token to: {access_token_file}")
    with open(access_token_file, "w", encoding="utf-8") as f:
        f.write(token_str.strip())
    print("[+] Token deployed successfully!")

    # 2. Make sure kaggle python package is installed
    try:
        import kaggle
    except ImportError:
        print("[*] Installing official kaggle python CLI...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "kaggle"])
        import kaggle

    # 3. Specify dataset (Fresh vs Rotten Fruit and Vegetables for Defect YOLO training)
    # We use a clean, standard fruit quality/defect dataset
    dataset_name = "kapturov/fruit-and-vegetable-dataset-fresh-vs-rotten"
    dest_folder = "dataset"

    print(f"[*] Downloading dataset: '{dataset_name}' from Kaggle...")
    try:
        # Set environment variable in python process
        os.environ["KAGGLE_API_TOKEN"] = token_str
        
        # Trigger download command
        cmd = f"kaggle datasets download -d {dataset_name} --unzip -p {dest_folder}"
        print(f"[*] Running command: {cmd}")
        subprocess.check_call(cmd, shell=True)
        print("[+] Download and extraction complete!")
        
    except Exception as e:
        print(f"[!] Downloader encountered error: {e}")

if __name__ == "__main__":
    main()
