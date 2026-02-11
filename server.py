from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse
import time

# 留言会存在这里
DATA_FILE = "messages.txt"

def load_messages():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return f.readlines()
    except:
        return []

def save_message(text):
    with open(DATA_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{time.ctime()}] {text}\n")

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

        msg_list = load_messages()

        html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>永久留言板</title>
</head>
<body>
<h1>我的留言板</h1>
<form action="/" method="post">
<input type="text" name="content" placeholder="输入留言" required>
<button type="submit">发送</button>
</form>
<hr>
<h3>留言：</h3>
"""
        for m in msg_list:
            html += f"<div>{m.strip()}</div>"

        html += "</body></html>"
        self.wfile.write(html.encode("utf-8"))

    def do_POST(self):
        length = int(self.headers["Content-Length"])
        data = self.rfile.read(length).decode()
        content = urllib.parse.parse_qs(data).get("content", [""])[0]
        if content:
            save_message(content)

        self.send_response(302)
        self.send_header("Location", "/")
        self.end_headers()

if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8080), Handler)
    print("服务器已启动：http://127.0.0.1:8080")
    server.serve_forever()

