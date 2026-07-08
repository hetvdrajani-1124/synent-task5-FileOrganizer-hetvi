import os
import shutil


source_folder = "test_folder"


file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Docs": [".pdf", ".doc", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv", ".avi"]
}


for folder in file_types:
    os.makedirs(os.path.join(source_folder, folder), exist_ok=True)


os.makedirs(os.path.join(source_folder, "Others"), exist_ok=True)


for file in os.listdir(source_folder):
    file_path = os.path.join(source_folder, file)

    
    if os.path.isdir(file_path):
        continue

    extension = os.path.splitext(file)[1].lower()
    moved = False

    for folder, extensions in file_types.items():
        if extension in extensions:
            shutil.move(file_path, os.path.join(source_folder, folder, file))
            print(f"{file} moved to {folder}")
            moved = True
            break

    if not moved:
        shutil.move(file_path, os.path.join(source_folder, "Others", file))
        print(f"{file} moved to Others")

print("File organization completed!")