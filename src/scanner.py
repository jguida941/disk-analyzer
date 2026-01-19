import os
import time
from datetime import datetime
from formatter import format_bytes_to_human_readable
debug = False

def scan_directory(path):
    """ Scan a directory and get file info. Returns a list of file info dictionaries."""
    file_info = []
    for root, dirs, files in os.walk(path):
        for file in files:
             # Attempt to get file info (may fail for broken symlinks or protected files) 
            try:
                file_path = os.path.join(root, file)
                file_info.append(get_file_info(file_path))
            except FileNotFoundError:
                pass
            except PermissionError:
                pass
            except Exception as e:
                print(f"Error: {e}")
    return file_info

def get_file_info(file_path):
    """Get size and modified time for a file. Returns dict with path, size, modified_time."""
    size = os.path.getsize(file_path)
    modified_time = os.path.getmtime(file_path)
    return {
        'path': file_path,
        'size': size,
        'modified_time': modified_time
    }

def get_top_folders(file_info):
    """Get top 10 folders by total size. Returns list of (folder_path, size) tuples."""
    folder_sizes = {}
    for file in file_info:
        # get the folder path
        folder_path = os.path.dirname(file['path'])
        if folder_path not in folder_sizes:
            folder_sizes[folder_path] = 0
        folder_sizes[folder_path] += file['size']
    return sorted(folder_sizes.items(), key=lambda x: x[1], reverse=True)[:10]
    

def get_top_file_types(file_info):
    """Get top 10 file extensions by total size. Returns list of (extension, size) tuples."""
    file_types = {}
    for file in file_info:
        # get the file extension
        file_type = os.path.splitext(file['path'])[1]
        if file_type not in file_types:
            file_types[file_type] = 0
        file_types[file_type] += file['size']
    return sorted(file_types.items(), key=lambda x: x[1], reverse=True)[:10]
    
def get_files_modified_in_last_24_hours(file_info):
    """Get files modified in the last 24 hours. Returns list of file info dicts."""
    return [file for file in file_info if file['modified_time'] > time.time() - 24 * 60 * 60] 

# Adjust if you want to see more then 10 suspicious files
def get_suspicious_growth(file_info):                                                                                         
      """Find largest log and cache files. Returns top 10 by size."""                                                           
      suspicious = [file for file in file_info if file['path'].endswith(('.log', '.cache'))]                                    
      return sorted(suspicious, key=lambda x: x['size'], reverse=True)[:10]  

if __name__ == "__main__" and debug:
    results = scan_directory(".")
    print(f"Found {len(results)} files")

    print("\nTop folders by size:")
    for folder, size in get_top_folders(results):
        print(f"  {folder}: {format_bytes_to_human_readable(size)}")

    print("\nTop file types by size:")
    for file_type, size in get_top_file_types(results):
        print(f"  {file_type}: {format_bytes_to_human_readable(size)}")

    print("\nFiles modified in the last 24 hours:")
    for file in get_files_modified_in_last_24_hours(results):
          print(f"  {file['path']}: {format_bytes_to_human_readable(file['size'])}, {datetime.fromtimestamp(file['modified_time']).strftime('%Y-%m-%d %H:%M')}")  


    print("\nSuspicious growth:")
    for file in get_suspicious_growth(results):
        print(f"  {file['path']}: {format_bytes_to_human_readable(file['size'])}")