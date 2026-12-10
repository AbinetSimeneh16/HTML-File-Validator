
import sys
from tokenizer import token
from validator import validate

if len(sys.argv) != 2:
    print("Usage: python html_validator.py <file.html>")
    sys.exit(1)

file_path = sys.argv[1]
print("File path:", file_path)

try:
    with open(file_path, "r", encoding="utf-8") as file:
        html_content = file.read()

    tokens = token(html_content)
    if tokens is None:
        sys.exit(1)
    result, message = validate(tokens)

    if result:
        print(message)
    else:
        print("Invalid HTML:", message)

except FileNotFoundError:
    print("Error: File not found.")

except OSError:
    print("Error: Could not read the file.")

    