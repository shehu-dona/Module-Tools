import argparse
import sys

# Set up the parser and describe our program (shown in --help)
parser = argparse.ArgumentParser(description="Implementing cat in python")      

# Define the arguments our program accepts (this only sets rules, it reads nothing yet)
parser.add_argument("paths", nargs="+")  # one or more file paths, stored as a list

parser.add_argument("-n", action="store_true") 

parser.add_argument("-b", action="store_true")

# Read the command line typed by the user and split it into flags and paths
args = parser.parse_args()

line_number = 1
exit_code = 0
for path in args.paths:
    try:
      with open(path, "r") as f:
        content = f.read()   
    except FileNotFoundError:
        print(f"cat: {path}: No such file or directory", file=sys.stderr)
        exit_code = 1
        continue
    for line in content.splitlines():
        if args.b:
            if line == "":
             print("")
            else:
             print(f"{line_number:6}\t{line}")  
             line_number += 1
        elif args.n:
          print(f"{line_number:6}\t{line}")   
          line_number += 1
        else:
            print(line)
            line_number += 1

sys.exit(exit_code)
