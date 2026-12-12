from pathlib import Path
import os

    
def readfileandfolder():
    path = Path('.')
    items = list(path.rglob('*'))
    for i, item in enumerate(items):
        print(f"{i+1} : {item}")


def createFile():
    try:
        readfileandfolder()
        name = input("Tell Your File Name: ")
        p = Path(name)
        if not p.exists():
            with open(p,"w") as fs:
                data = input("What You Want to Write in this file ")
                fs.write(data)
                
            print(f"File Created successfully")
        else:
            print("This file already exists ")
            
    except Exception as err:
        print(f"An error Occured as {err}")

    
def readfile():
    try:
        readfileandfolder()
        name = input("Which file you want to read")
        p = Path(name)
        if p.exists() and p.is_file():
            with open(p,'r') as fs:
                data = fs.read()
                print(data)
            print("Data readed Successfully ")
        else:
            print("The file doesnot exist")
    
    except Exception as err:
        print(f"An error occured as {err}")    

    
def updateFile():
    try:
        readfileandfolder()
        name = input("Tell which file you want to update ")
        p = Path(name)
        if p.exists and p.is_file():
            print("Press 1 for Changing the name of Your file ")
            print("Press 2 for overwriting the data from a file ")
            print("Press 3 for appending some content in your file ")
            
            res = int(input("Tell your response "))
            
            if res == 1:
                name2 = input("Tell Your new file name ")
                p2 = Path(name2)
                p.rename(p2)
            
            if res == 2:
                with open(p, 'w') as fs:
                    data = input("Tell What you want to overwrite in the data ")
                    fs.write(data)
                    
            if res == 3:
                        with open(p, 'a') as fs:
                            data = input("Tell What you want to append in the data ")
                            fs.write(" "+ data)
                
    except Exception as err:
        print(f"An error occures as {err}")  


def deleteFile():
    try:
        readfileandfolder()
        name = input("WHich file you want to delete ")
        p = Path(name)
        if p.exists() and p.is_file():
            os.remove(p)
            
            print("File remove successfully ")
            
        else:
            print("No such File exists ")
    
    except Exception as err:
        print(f"An error occured as {err}")
        
while True:
    print("Press 1 for Creating a file ")
    print("Press 2 for Reading a file")
    print("press 3 for Updating a file")
    print("Press 4 for Delete a file")
    print("Press 5 for close a program ")

    check = int(input("Enter Choice: "))

    if check == 1:
        createFile()

    if check ==2:
        readfile()
        
    if check ==3:
        updateFile()
        
    if check == 4:
        deleteFile()
    
    if check == 5:
        break