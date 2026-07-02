import os

dir = r"D:\workbench\ant-python-exercises-100p"
for root, dirs, files in os.walk(dir):
    for file in files:
        fpath = os.path.join(root, file)
        print(root)
        print(file)
        print(fpath)
        print()

