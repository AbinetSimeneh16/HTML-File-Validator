def update_line_num(text,line):
    for c in text:
        if c=="\n":
            line=line+1
    return line
def read_text(html,p,line):
    s=p
    while p<len(html):
        if html[p]=="<":
            break
        p=p+1
    text=html[s:p]
    newline=update_line_num(text,line)
    tok={
        "type":"text",
        "value":text,
        "line":line
    }
    return tok,p,newline
def read_tag(html,p,line):
    s=p
    if p + 1 < len(html) and html[p + 1].isspace():
        tok = {
            "type": "error",
            "value": html[p:p + 2],
            "line": line,
            "message": "Space is not allowed immediately after <"
            }
        return tok, p + 1, line
    quote=""
    while p<len(html):
        if html[p]=='"' or html[p]=="'":
            if quote=="":
                quote=html[p]
            elif quote==html[p]:
                quote=""
        elif html[p]==">" and quote=="":
            break
        p=p+1
    if p>=len(html):
        return None,p,line
    tag=html[s:p+1]
    newline=update_line_num(tag,line)
    tag_content = tag[1:-1].strip()

    if tag_content.startswith("/"):
        tag_content = tag_content[1:].strip()

    if tag_content == "":
        return None, p + 1, newline

    tag_name = tag_content.split()[0].rstrip("/")
    if not tag_name[0].isalpha():
        return None, p + 1, newline

    tok={
        "type":"tag",
        "value":tag,
        "name":tag_name,
        "line":line,
        "closing":tag.startswith("</"),
        "self_closing":tag.endswith("/>")
    }
    return tok,p+1,newline
def read_comment(html,p,line):
    s=p
    end=html.find("-->",p)
    if end==-1:
        return None,len(html),line
    comment=html[s:end+3]
    newline=update_line_num(comment,line)
    tok={
        "type":"comment",
        "value":comment,
        "line":line
        }
    return tok,end+3,newline
def read_doctype(html,p,line):
    s=p
    while p<len(html):
        if html[p]==">":
            break
        p=p+1
    if p>=len(html):
        return None,p,line
    doctype=html[s:p+1]
    newline=update_line_num(doctype,line)
    tok={
        "type":"doctype",
        "value":doctype,
        "line":line
    }
    return tok,p+1,newline
def token(html):
    tokens=[]
    p=0
    line=1
    while p<len(html):
        if html[p]!="<":
            tok,p,line=read_text(html,p,line)
            tokens.append(tok)
        elif html.startswith("<!--",p):
            tok,p,line=read_comment(html,p,line)
            if tok is None:
                print("Error: unfinished comment at line",line)
                return tokens
            tokens.append(tok)
        elif html[p:p+9].upper()=="<!DOCTYPE":
            tok,p,line=read_doctype(html,p,line)
            if tok is None:
                print("Error: unfinished DOCTYPE at line",line)
                return tokens
            tokens.append(tok)

        else:
            tok,p,line=read_tag(html,p,line)
            if tok is None:
                print("Error: unfinished tag at line",line)
                return tokens
            if tok["type"] == "error":
                print("Error:", tok["message"], "at line", tok["line"])
                return tokens
            tokens.append(tok)
    return tokens
html = """<!DOCTYPE html>
<html>
<head>
    <!-- Page information -->
    <title>My Website</title>
</head>
<body>
    <h1>Hello World</h1>
    <p>This is a test.</p>
    <img src="photo.jpg" alt="A > B">
    <br>
</body>
</html>"""

result = token(html)

for item in result:
    print(item)
html = "<!-- This comment never ends"

result = token(html)
print(result)
html = '<p title="Hello World>'

result = token(html)
print(result)
html = "< p>"
result = token(html)
print(result)
html = "< /p>"
result = token(html)
print(result)