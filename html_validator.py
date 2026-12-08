import sys

if len(sys.argv) !=2:
    print("Usage: python html_validator.py <file.html>")
    sys.exit(1)
file_path=sys.argv[1]
try:
    with open(file_path,"r",encoding="utf-8") as file:
        htmlcontent=file.read()
    print("File read successfully!")
    print(htmlcontent)
except FileNotFoundError:
    print("Error: File not found.")
except OSError:
    print("Error: could not read the file.")
    