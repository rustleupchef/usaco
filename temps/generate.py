import os
import sys

with open("temps/templates/main.cpp", 'r') as f:
    CPP = f.read()

with open("temps/templates/main.py", 'r') as f:
    PYTHON = f.read()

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

        with open(os.path.join(folder_dir, "main.py"), "w") as f:
            f.write(PYTHON)

        input_dir = os.path.join(folder_dir, "inputs")
        os.makedirs(input_dir, exist_ok=True)
        with open(os.path.join(input_dir, "input1.txt"), "w") as f:
            pass

        output_dir = os.path.join(folder_dir, "outputs")
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "output1.txt"), "w") as f:
            pass


if __name__ == "__main__":
    main(sys.argv[1:])