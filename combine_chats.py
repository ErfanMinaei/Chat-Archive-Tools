#!/usr/bin/env python3
import os
import sys
import glob

def main():
    # 1. Check command-line arguments
    if len(sys.argv) < 2:
        print("Usage: python3 combine_chats.py <folder_path> [output_file]")
        print("Example: python3 combine_chats.py ./chatsDB_1 combined.txt")
        print("If no output file is given, 'combined_chats.txt' will be used.")
        sys.exit(1)

    folder = sys.argv[1]
    if not os.path.isdir(folder):
        print(f"Error: Folder '{folder}' not found.")
        sys.exit(1)

    output_file = "combined_chats.txt"
    if len(sys.argv) >= 3:
        output_file = sys.argv[2]

    # 2. Find all chat files
    pattern = os.path.join(folder, "chat-*.txt")
    files = glob.glob(pattern)

    if not files:
        print(f"No 'chat-*.txt' files found in '{folder}'.")
        sys.exit(0)

    # 3. Sort A → Z (oldest → newest, based on the hex timestamp)
    files.sort()
    print(f"Found {len(files)} files. Sorting them from oldest to newest...")

    combined_content = []
    successful_reads = 0

    # 4. Read each file and collect its content
    for file_path in files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # Remove trailing whitespace so the @@@ sits cleanly on the next line
                combined_content.append(content.rstrip())
                successful_reads += 1
        except Exception as e:
            print(f"Warning: Could not read '{file_path}': {e}")

    # 5. Join all contents with @@@ on separate lines
    final_output = "\n@@@\n".join(combined_content)

    # 6. Write the final combined file
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(final_output)
        print(f"Done! Successfully combined {successful_reads} files into '{output_file}'")
    except Exception as e:
        print(f"Error writing to '{output_file}': {e}")

if __name__ == "__main__":
    main()