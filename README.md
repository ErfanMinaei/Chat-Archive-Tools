# Goftino Chat Archive Tools

A set of Python utilities to manage and merge exported chat files from the Goftino platform.

## Overview

These scripts help you process thousands of `chat-*.txt` files exported from the Goftino platform. Each filename follows the format:

```text
chat-<hex_timestamp><random_id>.txt
```

The first **8 hexadecimal characters** after `chat-` represent a Unix timestamp in hexadecimal.

This repository contains two utilities:

* **`cleanup_chats.py`** – Deletes chat files outside a specified date range.
* **`combine_chats.py`** – Merges all chat files into a single text file separated by `@@@`.

Both scripts are written in **Python 3** and require **no external dependencies**.

---

## Prerequisites

* Python **3.6+**
* Ubuntu (or any operating system with Python 3)

No additional packages are required.

Check your Python version:

```bash
python3 --version
```

---

# Script 1 — `cleanup_chats.py`

## Purpose

Deletes all `chat-*.txt` files that fall **outside** a specified date range while keeping only the files within that range.

---

## Usage

```bash
python3 cleanup_chats.py <folder_path> <start_date> <end_date>
```

### Arguments

| Argument      | Description                                  | Format                                             |
| ------------- | -------------------------------------------- | -------------------------------------------------- |
| `folder_path` | Directory containing the exported chat files | `/home/erfan/Downloads/Telegram Desktop/chatsDB_1` |
| `start_date`  | Start date (inclusive)                       | `YYYY-MM-DD`                                       |
| `end_date`    | End date (inclusive until 23:59:59 UTC)      | `YYYY-MM-DD`                                       |

---

## Example

Keep only chats between **July 2, 2026** and **July 4, 2026**:

```bash
python3 cleanup_chats.py "/home/erfan/Downloads/Telegram Desktop/chatsDB_1" 2026-07-02 2026-07-04
```

---

## Behavior

The script:

1. Scans every `chat-*.txt` file.
2. Reads the first 8 hexadecimal characters from the filename.
3. Converts them into a Unix timestamp.
4. Keeps files inside the specified range.
5. Marks all others for deletion.
6. Asks for confirmation before deleting.

Confirmation prompt:

```text
Type "yes" to continue:
```

> **Warning:** Deletion is irreversible.

---

## Timestamp Reference

| Date (UTC)           | Hex Timestamp |
| -------------------- | ------------- |
| June 11, 2026        | `6a2af1c7`    |
| July 2, 2026 (00:00) | `6a45aa00`    |
| July 4, 2026 (23:59) | `6a4993ff`    |

---

# Script 2 — `combine_chats.py`

## Purpose

Reads every `chat-*.txt` file, sorts them chronologically, and merges them into one text file.

Each chat is separated using:

```text
@@@
```

---

## Usage

```bash
python3 combine_chats.py <folder_path> [output_file]
```

### Arguments

| Argument      | Description                         | Default              |
| ------------- | ----------------------------------- | -------------------- |
| `folder_path` | Directory containing the chat files | Required             |
| `output_file` | Output filename                     | `combined_chats.txt` |

---

## Example

```bash
python3 combine_chats.py "/home/erfan/Downloads/Telegram Desktop/chatsDB_1" all_chats_2026.txt
```

---

## Sorting Behavior

Files are sorted alphabetically:

```text
A → Z
```

Because the filename begins with a hexadecimal Unix timestamp, alphabetical order is identical to chronological order.

Therefore:

```text
A → Z = Oldest → Newest
```

To reverse the order, edit the script:

```python
files.sort(reverse=True)
```

---

## Output Format

The merged output looks like:

```text
<content of first chat>
@@@
<content of second chat>
@@@
<content of third chat>
...
```

---

## Performance Notes

* Handles approximately **9,000+** chat files without issue.
* The final output may be several megabytes in size.
* The script reads all files into memory before writing the combined output.

For extremely large datasets (e.g., **50,000+** large files), memory optimization may be necessary.

---

# File Naming Convention

Each exported file follows this pattern:

```text
chat-<32_hex_digits>.txt
```

Example:

```text
chat-6a4994319dcb89d9c9b7....txt
```

The first **8 hexadecimal digits** encode the Unix timestamp.

This allows simple alphabetical sorting to perfectly match chronological order:

| Sort Order | Result          |
| ---------- | --------------- |
| A → Z      | Oldest → Newest |
| Z → A      | Newest → Oldest |

No filesystem metadata (such as **Date Modified**) is required.

---

# Troubleshooting

## Permission Denied

Make the scripts executable:

```bash
chmod +x cleanup_chats.py combine_chats.py
```

---

## Folder Path Contains Spaces

Always wrap the path in quotes:

```bash
python3 combine_chats.py "/home/erfan/Downloads/Telegram Desktop/chatsDB_1"
```

---

## Script Not Found

Run the script from its directory, or specify the full path:

```bash
python3 /path/to/cleanup_chats.py
```

---

# License

These utilities are provided **as-is** for internal and administrative use.

You are free to modify them to fit your workflow.

---

# Author

Created for managing exported **Goftino** chat archives.

Feel free to extend or customize the scripts as needed.
