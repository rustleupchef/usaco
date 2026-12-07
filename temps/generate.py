import os
import sys

with open("temps/templates/main.cpp", 'r') as f:
    CPP = f.read()

with open("temps/templates/check.py", 'r') as f:
    CHECK = f.read()

def main(arguments = []):
    size = int(arguments[0]) if len(arguments) > 0 else 3

    working_dir = "working"

    for i in range(size):
        folder_name = f"problem_{i + 1}"
        folder_dir = os.path.join(working_dir, folder_name)

        if os.path.exists(folder_dir):
            continue

        os.makedirs(folder_dir)

        with open(os.path.join(folder_dir, "main.cpp"), "w") as f:
            f.write(CPP)

        with open(os.path.join(folder_dir, "check.py"), "w") as f:
            f.write(CHECK)

        io_dir = os.path.join(folder_dir, "IO")
        os.makedirs(io_dir, exist_ok=True)


if __name__ == "__main__":
    main(sys.argv[1:])