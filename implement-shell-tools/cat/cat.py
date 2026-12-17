import argparse

parser = argparse.ArgumentParser(description="Implementing cat in python")      
parser.add_argument("path")
args = parser.parse_args()

with open(args.path, "r") as f:
    content = f.read()

print(content, end="")