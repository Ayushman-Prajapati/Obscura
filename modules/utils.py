import os

def list_files(folder):
    """List all files in a folder and return as a list."""
    files = [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]
    return files

def choose_file(folder):
    """Display files in folder and let user choose one."""
    files = list_files(folder)
    if not files:
        print(f"[!] No files found in {folder}")
        return None

    for i, f in enumerate(files, start=1):
        print(f"{i}. {f}")
    print("0. Back")

    choice = input("Select file number (0 to go back): ")
    if choice == "0":
        return None
    if not choice.isdigit() or int(choice) not in range(1, len(files)+1):
        print("[!] Invalid choice.")
        return None
    return os.path.join(folder, files[int(choice)-1])
