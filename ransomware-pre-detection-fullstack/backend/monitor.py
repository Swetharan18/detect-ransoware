def count_changes(directory):
    import os
    from time import time

    # Global variable to store the previous snapshot of file modification times
    if not hasattr(count_changes, "previous_snapshot"):
        count_changes.previous_snapshot = {}

    current_snapshot = {}
    new_files_count = 0

    # Iterate through the files in the specified directory
    for filename in os.listdir(directory):
        path = os.path.join(directory, filename)
        if os.path.isfile(path):
            mtime = os.path.getmtime(path)
            current_snapshot[path] = mtime

            # Check for new or modified files
            if path not in count_changes.previous_snapshot:
                new_files_count += 1  # New file detected
            elif count_changes.previous_snapshot[path] != mtime:
                new_files_count += 1  # Modified file detected

    # Update the previous snapshot for the next call
    count_changes.previous_snapshot = current_snapshot

    return new_files_count