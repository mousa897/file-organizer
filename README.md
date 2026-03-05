🗂️ File Organizer CLI
A Python command-line tool that automatically organizes files in a folder by sorting them into subfolders based on their file type.

Features
Sorts files into categories: Images, Videos, Documents, Music, Code, Archives, and Misc
Preview mode to see what will happen before actually moving anything
Simple and fast to run from the terminal

How to Use
Organize a folder:
python organizer.py --path "C:/path/to/your/folder"
Preview without moving files:
python organizer.py --path "C:/path/to/your/folder" --preview

File Categories
CategoryExtensionsImages.jpg, .jpeg, .png, .gif, .webp, .svgVideos.mp4, .mov, .avi, .mkvDocuments.pdf, .docx, .doc, .txt, .xlsx, .pptxMusic.mp3, .wav, .aacCode.py, .js, .html, .css, .java, .cppArchives.zip, .rar, .tar, .gzMiscanything else

Requirements
Python 3.x
No external libraries needed
