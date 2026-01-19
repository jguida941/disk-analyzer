from scanner import scan_directory, get_top_folders, get_top_file_types, get_files_modified_in_last_24_hours, get_suspicious_growth
from formatter import format_bytes_to_human_readable
from datetime import datetime
debug = False

def analyze_files(file_info):
    """Analyze file info and return top folders by size, top file types by size, files modified in the last 24 hours, and suspicious growth."""
    top_folders = get_top_folders(file_info)
    top_file_types = get_top_file_types(file_info)
    files_modified_in_last_24_hours = get_files_modified_in_last_24_hours(file_info)
    suspicious_growth = get_suspicious_growth(file_info)
    return top_folders, top_file_types, files_modified_in_last_24_hours, suspicious_growth

def print_analysis(top_folders, top_file_types, files_modified_in_last_24_hours, suspicious_growth):
    """Print analysis results to the terminal in a readable format."""
    print("\nTop folders by size:")
    for folder, size in top_folders:
        print(f"  {folder}: {format_bytes_to_human_readable(size)}")
    print("\nTop file types by size:")
    for file_type, size in top_file_types:
        print(f"  {file_type}: {format_bytes_to_human_readable(size)}")
    print("\nFiles modified in the last 24 hours:")
    for file in files_modified_in_last_24_hours:
        print(f"  {file['path']}: {format_bytes_to_human_readable(file['size'])}, {datetime.fromtimestamp(file['modified_time']).strftime('%Y-%m-%d %H:%M')}")  
    print("\nSuspicious growth:")
    for file in suspicious_growth:
        print(f"  {file['path']}: {format_bytes_to_human_readable(file['size'])}")

if __name__ == "__main__" and debug:
    results = scan_directory(".")
    print(f"Found {len(results)} files")