def secure_archive(filename, mode="read", content=""):
    if mode == "read":
        try:
            with open(filename) as f:
                data = f.read()
            return (True, data)
        except OSError as e:
            return (False, str(e))
    elif mode == "write":
        try:
            with open(filename, "w") as f:
                f.write(content)
            return (True, "Content successfully written to file")
        except OSError as e:
            return (False,str(e))

print("=== Cyber Archives Security ===")

print("Using 'secure_archive' to read from a nonexistent file:")
print(secure_archive("/not/existing/file"))

print("Using 'secure_archive' to read from an inaccessible file:")
print(secure_archive("/etc/master.passwd"))

print("Using 'secure_archive' to read from a regular file:")
result = secure_archive("ancient_fragment.txt")
print(result)

print("Using 'secure_archive' to write previous content to a new file:")
print(secure_archive("new_fragment.txt", "write", result[1]))
