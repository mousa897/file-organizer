import os
import shutil

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Music": [".mp3", ".wav", ".aac"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp"],
    "Archives": [".zip", ".rar", ".tar", ".gz"],
}

def organize_folder(folder_path):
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
        
        # Create the destination folder if it doesn't exist
        os.makedirs(destination_path, exist_ok=True)
        
        # Move the file
        shutil.move(file_path, os.path.join(destination_path, file))
        print(f"Moved: {file} → {destination_folder}/")

folder = input("Enter the folder path to organize: ")
organize_folder(folder)
print("Done! Your folder has been organized.")








