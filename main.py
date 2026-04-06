import os
import time
from folders import Folder
from analytics import Analytics


GLOBAL_FOLDER = 'Toolbar'

def delete_all():
    for _ in os.listdir(GLOBAL_FOLDER): Folder.delete(os.path.join(GLOBAL_FOLDER,_))

def main():
    Folder.create(GLOBAL_FOLDER)
    while True:
        time.sleep(2)
        data = Analytics.all()
        delete_all()
        for i in data:
            path = os.path.join(GLOBAL_FOLDER, i.text)
            Folder.create(path)
            Folder.set_icon(path, i.icon)
        

if __name__ == "__main__":
    main()
