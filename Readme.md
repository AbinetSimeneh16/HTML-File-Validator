# HTML File Validator

A command-line HTML validator built in Python. The program reads an HTML file, tokenizes its contents, and checks whether its tags are properly matched and whether the document follows the required HTML structure.

## Features

- Reads HTML files through command-line arguments.
- Tokenizes HTML into tags, text, comments, and DOCTYPE declarations.
- Tracks line numbers to identify errors.
- Uses a stack to validate opening and closing tag pairs.
- Detects mismatched, unexpected, and unclosed tags.
- Handles void elements such as `img`, `br`, `hr`, `meta`, `link`, and `input`.
- Validates the required document structure:
  - One `<!DOCTYPE html>` declaration.
  - One `<html>` root element.
  - One `<head>` element followed by one `<body>` element.
- Handles comments and whitespace around the HTML root.
- Detects unfinished tags and comments.
- Reports validation errors with line numbers where applicable.

## Technologies Used

- Python 3
- Data Structures and Algorithms
- Stack (LIFO)

## Project Structure

```text
HTMLFileValidator/
│
├── html_validator.py
├── tokenizer.py
├── validator.py
├── stack.py
│
└── test_files/
    ├── valid.html
    ├── invalid.html
    ├── unclosed_tag.html
    ├── missing_doctype.html
    ├── missing_head.html
    ├── missing_body.html
    └── ...
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/AbinetSimeneh16/HTML-File-Validator.git
```

### 2. Navigate to the project directory

```bash
cd HTML-File-Validator
```

### 3. Run the validator

```bash
python html_validator.py path/to/file.html
```

For example:

```bash
python html_validator.py test_files/valid.html
```

## Example Output

For a valid HTML file:

```text
HTML file is valid!
```

For an invalid HTML file:

```text
Invalid HTML: Expected </p> but found </body> at line 7
```

For a missing file:

```text
Error: File not found.
```

## Testing

The `test_files/` directory contains sample HTML files used to test the validator.

The test cases cover:

- Valid HTML documents.
- Mismatched and unclosed tags.
- Missing and duplicate structural elements.
- Incorrect document structure.
- Invalid text placement.
- Nested structural elements.
- Void elements.
- Unfinished tags and comments.

Run individual test files using the same command shown in the usage section.

## Implementation

The project is divided into four main Python files:

| File | Responsibility |
|---|---|
| `html_validator.py` | Handles command-line arguments, file reading, and program execution. |
| `tokenizer.py` | Reads HTML content and converts it into tokens. |
| `stack.py` | Implements the stack data structure. |
| `validator.py` | Checks tag matching and HTML document structure. |
