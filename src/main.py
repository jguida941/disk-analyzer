import argparse
from analyzer import analyze_files
from scanner import scan_directory
from formatter import format_bytes_to_human_readable
from datetime import datetime
debug = True

def main():
    """Main function to parse command line arguments and call the scanner, analyzer, and formatter."""
    parser = argparse.ArgumentParser(description='Scan a directory and analyze the files.')
    parser.add_argument('path', type=str, help='The path to scan.')
    parser.add_argument('--folders', action='store_true', help='Show top folders by size')                                        
    parser.add_argument('--types', action='store_true', help='Show top file types by size')                                       
    parser.add_argument('--recent', action='store_true', help='Show recently modified files')                                     
    parser.add_argument('--suspicious', action='store_true', help='Show suspicious growth files')                                     
    args = parser.parse_args()

    results = scan_directory(args.path)
    print(f"Found {len(results)} files")
    top_folders, top_file_types, files_modified_in_last_24_hours, suspicious_growth = analyze_files(results)
   
    # If not flags then show everything
    show_all = not (args.folders or args.types or args.recent or args.suspicious)

    # Show top folders by size
    if show_all or args.folders:
        print("\nTop folders by size:")
        for folder, size in top_folders:
            print(f"  {folder}: {format_bytes_to_human_readable(size)}")

    # Show top file types by size
    if show_all or args.types:
        print("\nTop file types by size:")
        for file_type, size in top_file_types:
            print(f"  {file_type}: {format_bytes_to_human_readable(size)}")

    # Show recently modified files
    if show_all or args.recent:
        print("\nRecently modified files:")
        for file in files_modified_in_last_24_hours:
            print(f"  {file['path']}: {format_bytes_to_human_readable(file['size'])}, {datetime.fromtimestamp(file['modified_time']).strftime('%Y-%m-%d %H:%M')}")

    # Show suspicious growth files
    if show_all or args.suspicious:
        print("\nSuspicious growth files:")
        for file in suspicious_growth:
            print(f"  {file['path']}: {format_bytes_to_human_readable(file['size'])}")

if __name__ == "__main__" and debug:
    main()
    