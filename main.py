import os
import re
import shutil

INPUT_DIR = "./work_dir/input"
OUTPUT_DIR = "./work_dir/output"

def create_folder(path: str):
    if not os.path.exists(path):
        os.makedirs(path)


def copy_file_tuple(root, file_tuple):
    source_path=root+"/"+file_tuple[0]
    destination_path = root.replace(INPUT_DIR, OUTPUT_DIR)+"/"
    create_folder(destination_path)
    shutil.copyfile(source_path, destination_path+file_tuple[1])


for (root,dirs,files) in os.walk(INPUT_DIR,topdown=True):
    files_with_timestamp = []
    if files:
        for f in files:
            # Checking if timestamp present in filename
            check = re.findall(r"\(\d{4}_\d{2}_\d{2} \d{2}_\d{2}_\d{2} \w*\)", f)
            if check:
                # Creating list of tuples (full_filename, filename, timestamp)
                files_with_timestamp.append((f,''.join([i.strip() for i in f.split(check[-1])]),check[-1])) 
        
        files_with_timestamp.sort()

        for i in range(1, len(files_with_timestamp)):
            if files_with_timestamp[i-1][1] != files_with_timestamp[i][1]:
                file_tuple = files_with_timestamp[i-1]
                copy_file_tuple(root, file_tuple)
                
        
        file_tuple = files_with_timestamp[-1]
        copy_file_tuple(root, file_tuple)

    

    
