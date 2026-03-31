import os
import shutil

def copy_static_to_public(src, dst):
    if os.path.exists(dst):
        shutil.rmtree(dst)
        #print(f"Deleted existing directory: {dst}")

    os.mkdir(dst)
    #print(f"Created directory: {dst}")
    copy_contents(src, dst)

def copy_contents(src, dst):
    for item in os.listdir(src):
        src_path = os.path.join(src, item)
        dst_path = os.path.join(dst, item)

        if os.path.isfile(src_path):
            shutil.copy(src_path, dst_path)
            #print(f"Copied file: {src_path} -> {dst_path}")
        else:
            os.mkdir(dst_path)
            #print(f"Created directory: {dst_path}")
            copy_contents(src_path, dst_path)