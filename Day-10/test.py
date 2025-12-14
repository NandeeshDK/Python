import os
folders= input( " please provide lsit of folder in spaces in between ").split(" ")

for folder in folders:
    try:
      files = os.listdir(folder)
    except FileNotFoundError:
       print(f"please proivide valid folder name {folder} , looks like the folder does not exists")
       continue

    print(files)

