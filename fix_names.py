import os

root = "."

for subdir, dirs, files in os.walk(root):
    for file in files:
        # Remove all problematic spaces and clean name
        new_file = file.replace(" ", "_").strip()

        old_path = os.path.join(subdir, file)
        new_path = os.path.join(subdir, new_file)

        if old_path != new_path:
            os.rename(old_path, new_path)

print("All filenames cleaned!")