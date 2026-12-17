import argparse

# Set up the parser and describe our program (shown in --help)
parser = argparse.ArgumentParser(description="Implementing cat in python")      

# Define the arguments our program accepts (this only sets rules, it reads nothing yet)

parser.add_argument("paths",nargs="+")  # one or more file paths, stored as a list

parser.add_argument("-n", action="store_true")# optional flag: True if -n is given, otherwise False

# Read the command line typed by the user and split it into flags and paths
args = parser.parse_args()

print(args.n)

line_number = 1
for path in args.paths:
    with open(path, "r") as f:
        content = f.read()     
    for line in content.splitlines():
        if args.n:
          print(f"{line_number:6}\t{line}")   
          line_number += 1
        else:
            print(line)
            line_number += 1
