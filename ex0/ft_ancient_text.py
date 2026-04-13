import sys


def ft_ancient_text(filename: str) -> None:
    print("=== Cyber Archives Recovery ===")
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
        print(f"Error opening file '{filename}': {e}")

if len(sys.argv) != 2:
    print(f"Usage: ft_ancient_text.py <file>")
else:
    ft_ancient_text(sys.argv[1])
