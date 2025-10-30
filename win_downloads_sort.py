from pathlib import Path
import winreg
import os
import shutil

 
#Finds the download folder of the user through the registry. 
def getDownloadPath():
    reg_key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders")

    downloads_path = winreg.QueryValueEx(reg_key, "{374DE290-123F-4565-9164-39C4925E467B}")[0]

    winreg.CloseKey(reg_key)
    return downloads_path


#Gets all the file names inside the download folder.
def scanFiles(dl_path):
    dl_folder = os.listdir(dl_path)
    files_categorized = {}
    ext = {'.doc' : 'Docs', '.docx': 'Docs', '.pdf' :'PDFs', '.jpg':'Images', '.png':'Images'}

    for f in dl_folder:
        ext_end = os.path.splitext(f)[1].lower()
        if ext_end in ext:
            matching_folder = ext[ext_end]

            #setdefault is the best way to check if our hashmap already has a key initialized or not.
            #If it isn't, it initializes.
            #We combine it with .append to insert our elements after the check.
            files_categorized.setdefault(matching_folder, []).append(f)
                                                                        
    print('Files scanned. Found files will have been appended.')
    return files_categorized


# Create folder if needed. Return the path of the folder either way.
def checkDocFolder(dl_path, cat):
    
    cat_p = os.path.join(dl_path, cat)
    if not os.path.exists(cat_p):
        os.makedirs(cat_p)
        print(f'Folder was created: {cat_p}. Proceeding.')
    else:
        print(f'Folder {cat_p} already exists. Proceeding.')
    return cat_p

# The big one. For each category in the dictionary, we get the category's folder path.
# shutil.move takes the source path of each file in our hashmap categories...
# And changes it to the destination path.
# shutil is also great because it copies files to a new drive and deletes them in the old destination.
def transferFiles(dl_path, files_categorized):
    print('transferFiles begin')
    try:
        for cat in files_categorized:
            name = cat
            cat_p = checkDocFolder(dl_path, name)
            for file in files_categorized[cat]:
                src = os.path.join(dl_path, file)
                dest = os.path.join(cat_p, file)
                print(f"Moving {file} from {dl_path} to {cat_p}.")
                try:
                    shutil.move(src,dest)
                except OSError as e:
                    print(f"ERROR:{e}")
                    return False
    except Exception as e:
        print(f"ERROR:{e}")
        return False
    return True


### MAIN BEGIN ###

if __name__ == "__main__":
    dl_path = getDownloadPath() #Finds Download Folder path through the windows registry.
    files_categorized = scanFiles(dl_path)
    if files_categorized:
        if not(transferFiles(dl_path, files_categorized)):
            print('Check your code!!')
        else:
            print('Check your folders!!')
    else:
        print('No files found to transfer. END PREMATURELY.')

### MAIN END 







