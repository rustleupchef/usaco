#Problem 22 checker
import subprocess
import os
import difflib

def main():
    subprocess.run(["g++", "main.cpp"])
    highest = max([int(f.split(".")[0]) for f in os.listdir("IO")])

    for i in range(1, highest + 1):
        with open(f"IO/{i}.in", "r") as f:
            result = subprocess.run(["./a.out"], stdin=f, capture_output=True, text=True)
            output = result.stderr if result.stderr else result.stdout
            f.close()
        
        with open(f"IO/{i}.out", "r") as f:
            outputCheck = f.read()
            f.close()
        
        diff = difflib.Differ().compare(output.split("\n"), outputCheck.split("\n"))
        print("\n".join(diff))
        print(f'Test {i}: {"✅" if outputCheck == output else "❎"}')
    os.remove("a.out")
        
if __name__ == "__main__":
    main()