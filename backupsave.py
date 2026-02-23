import os
import shutil
import argparse
from datetime import datetime

def backup_save(filename):
    # Expand %appdata% to the actual path
    appdata = os.path.expandvars('%APPDATA%')
    source_dir = os.path.join(appdata, 'Factorio', 'saves')
    
    # Source path can be a .zip file or a directory
    source_path = os.path.join(source_dir, filename)
    
    # Try adding .zip if not found and not already present
    if not os.path.exists(source_path) and not filename.endswith('.zip'):
        source_path_zip = source_path + ".zip"
        if os.path.exists(source_path_zip):
            source_path = source_path_zip

    # Check if source exists
    if not os.path.exists(source_path):
        print(f"Error: Source save not found: {source_path}")
        print(f"Looked in: {source_dir}")
        return

    # Strip extension for directory structure
    name_clean = filename.replace('.zip', '')
    
    # Prepare destination path
    # D:\backups\Factorio\saves\[name]\[date]\[name]
    date_str = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    backup_base_dir = r"D:\backups\Factorio\saves"
    dest_dir = os.path.join(backup_base_dir, name_clean, date_str)
    
    # Create the destination directory
    os.makedirs(dest_dir, exist_ok=True)
    
    # Final destination path (keeping the same filename/foldername)
    final_name = os.path.basename(source_path)
    dest_path = os.path.join(dest_dir, final_name)

    try:
        if os.path.isdir(source_path):
            shutil.copytree(source_path, dest_path)
        else:
            shutil.copy2(source_path, dest_path)
        print(f"Successfully backed up '{final_name}' to '{dest_path}'")
    except Exception as e:
        print(f"Error during backup: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Backup Factorio save files.")
    parser.add_argument("--filename", required=True, help="The name of the save file (with or without .zip)")
    
    args = parser.parse_args()
    backup_save(args.filename)
