import os

dirname = "test_directory"
if not os.path.exists(dirname):
    os.mkdir(dirname)
    print("Directory created successfully.")
else:
    print("Directory already exists.")
