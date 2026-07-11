#!/usr/bin/env python3
import os
import sys
import datetime

def parse_date(date_str):
    """
    Converts YYYY-MM-DD to a UTC Unix timestamp (integer).
    Example: '2026-07-02' -> 1782950400
    """
    dt = datetime.datetime.strptime(date_str, "%Y-%m-%d")
    return int(dt.replace(tzinfo=datetime.timezone.utc).timestamp())

def main():
    # 1. Check command-line arguments
    if len(sys.argv) != 4:
        print("Usage: python3 cleanup_chats.py <folder_path> <start_date> <end_date>")
        print("Date format: YYYY-MM-DD")
        print("Example: python3 cleanup_chats.py /home/erfan/Downloads/Telegram\\ Desktop/chatsDB_1 2026-07-02 2026-07-04")
        sys.exit(1)

    folder = sys.argv[1]
    start_date_str = sys.argv[2]
    end_date_str = sys.argv[3]

    # 2. Validate folder
    if not os.path.isdir(folder):
        print(f"Error: Folder '{folder}' does not exist.")
        sys.exit(1)

    # 3. Convert dates to timestamps (inclusive: start 00:00, end 23:59:59)
    start_ts = parse_date(start_date_str)
    end_ts = parse_date(end_date_str) + 86399  # add 23:59:59 seconds

    print(f"Scanning: {folder}")
    print(f"Keeping files from {start_date_str} 00:00 to {end_date_str} 23:59 (UTC)")

    files_to_delete = []
    files_to_keep = []

    # 4. Scan all files in the folder
    for filename in os.listdir(folder):
        # Only process files that match your chat pattern
        if not filename.startswith("chat-") or not filename.endswith(".txt"):
            continue

        # Extract the first 8 hex characters after "chat-"
        try:
            hex_part = filename.split('-')[1][:8]
            file_ts = int(hex_part, 16)  # convert hex to decimal timestamp
        except (IndexError, ValueError):
            print(f"Skipping unrecognized file: {filename}")
            continue

        full_path = os.path.join(folder, filename)

        # Check if the file is within your date range
        if start_ts <= file_ts <= end_ts:
            files_to_keep.append(full_path)
        else:
            files_to_delete.append(full_path)

    print(f"\nFiles to keep: {len(files_to_keep)}")
    print(f"Files to delete: {len(files_to_delete)}")

    # 5. If nothing to delete, exit early
    if not files_to_delete:
        print("No files to delete. Done!")
        return

    # 6. Safety confirmation before deleting anything
    confirm = input("\nAre you sure you want to DELETE these files? (type 'yes' to confirm): ")
    if confirm.lower() != 'yes':
        print("Operation aborted. No files were deleted.")
        return

    # 7. Delete the files
    print("Deleting files...")
    for file_path in files_to_delete:
        try:
            os.remove(file_path)
        except OSError as e:
            print(f"Error deleting {file_path}: {e}")

    print("Done!")

if __name__ == "__main__":
    main()