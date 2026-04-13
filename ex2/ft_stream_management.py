import sys

def ft_stream_management(filename: str) -> None:
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")
    try:
        f = open(filename)
        content = f.read()
        f.close()
        print("---")
        print(content, end="")
        print("---")
        print(f"File '{filename}' closed.")
    except OSError as e:
        sys.stderr.write(f"[STDERR] Error opening file '{filename}': {e}\n")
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

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    new_filename = sys.stdin.readline().rstrip("\n")

    if new_filename == "":
        print("Not saving data.")
    else:
        print(f"Saving data to '{new_filename}'")
        try:
            f = open(new_filename, "w")
            f.write(new_content)
            f.close()
            print(f"Data saved in file '{new_filename}'.")
        except OSError as e:
            sys.stderr.write(f"[STDERR] Error opening file '{new_filename}': {e}\n")
            print("Data not saved.")
if len(sys.argv) != 2:
    print("Usage: ft_stream_management.py <file>")
else:
    ft_stream_management(sys.argv[1])
