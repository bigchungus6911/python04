import sys


def ft_archive_creation(filename: str) -> None:
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}")
    try:
        f = open(filename)
        content = f.read()
        f.close()
        print("---")
        print(content, end="")
        print("---")
        print(f"File '{filename}' closed.")
    except OSError as e:
        print(f"Error opening file '{filename}': {e}")
        return

    lines = content.splitlines()
    new_lines = []
    for line in lines:
        new_lines.append(line + "#")
    new_content = "\n".join(new_lines) + "\n"

    print("Transform data:")
    print("---")
    print(new_content, end="")
    print("---")

    new_filename = input("Enter new file name (or empty): ")

    if new_filename == "":
        print("Not saving data.")
    else:
        print(f"Saving data to '{new_filename}'")
        f = open(new_filename, "w")
        f.write(new_content)
        f.close()
        print(f"Data saved in file '{new_filename}'")

if len(sys.argv) != 2:
    print("Usage: ft_archive_creation.py <file>")
else:
    ft_archive_creation(sys.argv[1])
