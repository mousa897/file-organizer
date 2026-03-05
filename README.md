# 🗂️ File Organizer CLI

A Python command-line tool that automatically organizes files in a folder by sorting them into subfolders based on their file type.

## Features

- Sorts files into categories: Images, Videos, Documents, Music, Code, Archives, and Misc
- Preview mode to see what will happen before actually moving anything
- Simple and fast to run from the terminal

## How to Use

Organize a folder:
```
python organizer.py --path "C:/path/to/your/folder"
```

Preview without moving files:
```
python organizer.py --path "C:/path/to/your/folder" --preview
```

## File Categories

| Category | Extensions |
|----------|------------|
| Images | .jpg, .jpeg, .png, .gif, .webp, .svg |
| Videos | .mp4, .mov, .avi, .mkv |
| Documents | .pdf, .docx, .doc, .txt, .xlsx, .pptx |
| Music | .mp3, .wav, .aac |
| Code | .py, .js, .html, .css, .java, .cpp |
| Archives | .zip, .rar, .tar, .gz |
| Misc | anything else |

## Requirements

- Python 3.x
- No external libraries needed
```

3. Then push it to GitHub:
```
git add README.md
git commit -m "Add README"
git push
