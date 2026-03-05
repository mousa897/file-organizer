import os
import shutil
import argparse

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Music": [".mp3", ".wav", ".aac"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
}

def organize_folder(folder_path,  preview=False):
    # Get a list of everything in the folder
    files = os.listdir(folder_path)
    
    for file in files:
        # Build the full path of the file
        file_path = os.path.join(folder_path, file)
        
        # Skip folders, we only want files
        if os.path.isdir(file_path):
            continue
        
        # Get the file extension e.g. ".jpg"
        file_extension = os.path.splitext(file)[1].lower()
        
        # Find which category this extension belongs to
        destination_folder = "Misc"  # default if no match found
        for folder_name, extensions in FILE_TYPES.items():
            if file_extension in extensions:
                destination_folder = folder_name
                break
        
        # Build the full path of the destination folder
        destination_path = os.path.join(folder_path, destination_folder)

        
        # Move the file
        if preview:
            print(f"Preview: {file} → {destination_folder}/")
        else:             
            # Create the destination folder if it doesn't exist
            os.makedirs(destination_path, exist_ok=True)

            shutil.move(file_path, os.path.join(destination_path, file))
            print(f"Moved: {file} → {destination_folder}/")



parser = argparse.ArgumentParser(description="Organize files in a folder by type")
parser.add_argument("--path", required=True, help="Path to the folder you want to organize")
parser.add_argument("--preview", action="store_true", help="Preview changes without moving files")
args = parser.parse_args()

organize_folder(args.path, preview=args.preview)

if args.preview:
    print("Preview done! No files were moved.")
else:
    print("Done! Your folder has been organized.")








