import os
import re
import shutil

input_dir = "./work_dir/input/small_banch"
output_dir = "./work_dir/output"

for (root,dirs,files) in os.walk(input_dir,topdown=True):
    files_with_timestamp = []
    if files:
        for f in files:
            # Checking if timestamp present in filename
            check = re.findall(r"\(\d{4}_\d{2}_\d{2} \d{2}_\d{2}_\d{2} \w*\)", f)
            if check:
                # Creating list of touples (full_filename, filename, timestamp)
                files_with_timestamp.append((f,''.join([i.strip() for i in f.split(check[-1])]),check[-1])) 
        
        files_with_timestamp.sort()
        for i in range(1, len(files_with_timestamp)):
            if files_with_timestamp[i-1][1] != files_with_timestamp[i][1]:
                print(files_with_timestamp[i-1])
        print(files_with_timestamp[-1])

    

    
