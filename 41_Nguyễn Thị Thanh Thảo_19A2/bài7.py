import os

os.mkdir("my_project")

os.mkdir("my_project/src")
os.mkdir("my_project/docs")
os.mkdir("my_project/data")

with open("my_project/src/main.py", "w", encoding="utf-8") as f:
    pass

with open("my_project/docs/README.md", "w", encoding="utf-8") as f:
    pass

with open("my_project/data/input.txt", "w", encoding="utf-8") as f:
    pass

print("Cau truc thu muc my_project:")

ds_folder = os.listdir("my_project")
for folder in ds_folder:
    print(folder)
    duong_dan = "my_project/" + folder
    if os.path.isdir(duong_dan):
        ds_file = os.listdir(duong_dan)
        for file in ds_file:
            print("   " + file)
