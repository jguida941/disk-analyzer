debug = True

def format_bytes_to_human_readable(bytes):
    """Convert bytes to human-readable sizes (KB, MB, GB). Returns string."""
    if bytes < 1024:
        return f"{bytes} B"
    elif bytes < 1024 * 1024:
        return f"{bytes / 1024:.2f} KB"
    elif bytes < 1024 * 1024 * 1024:
        return f"{bytes / 1024 / 1024:.2f} MB"
    else:
        return f"{bytes / 1024 / 1024 / 1024:.2f} GB"


if __name__ == "__main__" and debug:
    print(format_bytes_to_human_readable(1024)) # Should print 1.00 KB
    print(format_bytes_to_human_readable(1024 * 1024)) # Should print 1.00 MB
    print(format_bytes_to_human_readable(1024 * 1024 * 1024)) # Should print 1.00 GB








