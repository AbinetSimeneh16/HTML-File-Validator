
from stack import Stack

VOID_ELEMENTS = ["br", "hr", "img", "meta", "link", "input"]


def check_tags(tokens):
    stack = Stack()

    for tok in tokens:
        if tok["type"] != "tag":
            continue

        name = tok["name"].lower()
        line = tok["line"]

        if tok["closing"]:
            if name in VOID_ELEMENTS:
                return False, f"Void element </{name}> cannot have a closing tag at line {line}"

            if stack.is_empty():
                return False, f"Unexpected closing tag </{name}> at line {line}"

            top = stack.peek()

            if top["name"] != name:
                return False, f"Expected </{top['name']}> but found </{name}> at line {line}"

            stack.pop()

        else:
            if name in VOID_ELEMENTS:
                continue

            if tok["self_closing"]:
                return False, f"Unexpected self-closing tag <{name}/> at line {line}"

            stack.push({
                "name": name,
                "line": line
            })

    if not stack.is_empty():
        top = stack.peek()
        return False, f"Unclosed <{top['name']}> opened at line {top['line']}"

    return True, "All tags are properly matched."


def check_structure(tokens):
    doctype_count = 0
    html_count = 0
    html_opened = False
    html_closed = False

    direct_children = []
    stack = Stack()

    for tok in tokens:

        if tok["type"] == "doctype":
            doctype_count += 1

            if doctype_count > 1:
                return False, f"Multiple DOCTYPE declarations at line {tok['line']}"

            if html_opened:
                return False, f"DOCTYPE must appear before html at line {tok['line']}"

            if tok["value"].strip().upper() != "<!DOCTYPE HTML>":
                return False, f"Invalid DOCTYPE at line {tok['line']}"

        elif tok["type"] == "text":
            if not html_opened or html_closed:
                if tok["value"].strip() != "":
                    return False, f"Text is not allowed outside html at line {tok['line']}"

            elif stack.is_empty() and tok["value"].strip() != "":
                return False, f"Text is not allowed directly inside html at line {tok['line']}"

        elif tok["type"] == "tag":
            name = tok["name"].lower()
            line = tok["line"]

            if name == "html":

                if tok["closing"]:
                    if not html_opened:
                        return False, f"Unexpected closing html tag at line {line}"

                    if html_closed:
                        return False, f"Multiple closing html tags at line {line}"

                    html_closed = True

                else:
                    html_count += 1

                    if html_count > 1:
                        return False, f"Multiple html elements at line {line}"

                    if doctype_count != 1:
                        return False, f"DOCTYPE must appear before html at line {line}"

                    html_opened = True

            else:
                if not html_opened or html_closed:
                    return False, f"Tag <{name}> is outside the html element at line {line}"

                if tok["closing"]:
                    if not stack.is_empty():
                        stack.pop()

                else:
                    if name in ["head", "body"] and not stack.is_empty():
                        return False, f"{name} must be a direct child of html at line {line}"

                    if stack.is_empty():
                        direct_children.append(name)

                        if len(direct_children) == 1 and name != "head":
                            return False, f"head must be the first child of html at line {line}"

                        if len(direct_children) == 2 and name != "body":
                            return False, f"body must be the second child of html at line {line}"

                        if len(direct_children) > 2:
                            return False, f"Extra element inside html at line {line}"

                    if name not in VOID_ELEMENTS:
                        stack.push({"name": name, "line": line})

    if doctype_count != 1:
        return False, "Missing DOCTYPE declaration"

    if html_count != 1:
        return False, "Missing html root element"

    if not html_closed:
        return False, "Missing closing html tag"

    if direct_children != ["head", "body"]:
        return False, "html must contain exactly one head followed by one body"

    return True, "HTML document structure is valid."


def validate(tokens):
    result, message = check_tags(tokens)

    if not result:
        return False, message

    result, message = check_structure(tokens)

    if not result:
        return False, message

    return True, "HTML file is valid!"



