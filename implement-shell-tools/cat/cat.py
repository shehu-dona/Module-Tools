import argparse

parser = argparse.ArgumentParser(description="Implementing cat in python")      
parser.add_argument("paths",nargs="+")
args = parser.parse_args()

for path in args.paths:
    with open(path, "r") as f:
        content = f.read()        
    print(content, end="")