import os
import shutil

def list_directory(path='.'):
    print(f"\nContents of {os.path.abspath(path)}:")
    for item in os.listdir(path):
        print("📁" if os.path.isdir(os.path.join(path, item)) else "📄", item)
    print()

def create_file(path):
    with open(path, 'w') as f:
        content = input("Enter content for the file: ")
        f.write(content)
    print(f"File created: {path}")

def create_folder(path):
    os.makedirs(path, exist_ok=True)
    print(f"Folder created: {path}")

def delete_file(path):
    if os.path.isfile(path):
        os.remove(path)
        print(f"File deleted: {path}")
    else:
        print("File not found.")

def delete_folder(path):
    if os.path.isdir(path):
        shutil.rmtree(path)
        print(f"Folder deleted: {path}")
    else:
        print("Folder not found.")

def move_item(src, dest):
    shutil.move(src, dest)
    print(f"Moved from {src} to {dest}")

def rename_item(src, new_name):
    if os.path.exists(src):
        base = os.path.dirname(src)
        new_path = os.path.join(base, new_name)
        os.rename(src, new_path)
        print(f"Renamed to {new_path}")
    else:
        print("Source not found.")

def read_file(path):
    if os.path.isfile(path):
        with open(path, 'r') as f:
            print("\n--- File Content ---")
            print(f.read())
            print("--------------------")
    else:
        print("File not found.")

def write_to_file(path):
    if os.path.isfile(path):
        with open(path, 'a') as f:
            content = input("Enter content to append: ")
            f.write("\n" + content)
        print("Content written.")
    else:
        print("File not found.")

def menu():
    while True:
        print("""
===== File Manager System =====
1. List Directory
2. Create File
3. Create Folder
4. Delete File
5. Delete Folder
6. Move File/Folder
7. Rename File/Folder
8. Read File
9. Write to File
10. Exit
""")
        choice = input("Enter choice: ")

        if choice == '1':
            path = input("Enter path (leave blank for current): ") or "."
            list_directory(path)
        elif choice == '2':
            path = input("Enter file path to create: ")
            create_file(path)
        elif choice == '3':
            path = input("Enter folder path to create: ")
            create_folder(path)
        elif choice == '4':
            path = input("Enter file path to delete: ")
            delete_file(path)
        elif choice == '5':
            path = input("Enter folder path to delete: ")
            delete_folder(path)
        elif choice == '6':
            src = input("Enter source path: ")
            dest = input("Enter destination path: ")
            move_item(src, dest)
        elif choice == '7':
            src = input("Enter current file/folder path: ")
            new_name = input("Enter new name: ")
            rename_item(src, new_name)
        elif choice == '8':
            path = input("Enter file path to read: ")
            read_file(path)
        elif choice == '9':
            path = input("Enter file path to write to: ")
            write_to_file(path)
        elif choice == '10':
            print("Exiting File Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    menu()
