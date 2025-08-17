import os

from flask import Flask, send_file

app = Flask(__name__)

@app.route("/")
def index():
    return send_file('src/index.html')

def main():
    app.run()

if __name__ == "__main__":
    main()
