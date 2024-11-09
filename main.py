from flask import Flask, jsonify, render_template, request, send_file, redirect, url_for
from markupsafe import escape

app = Flask(__name__)

gl_clipboard = ""

@app.route("/")
def index_page():
    return redirect(url_for('clip_page'), code=301)

@app.route("/clip")
def clip_page():
    return render_template('index.html', tab_name='ClipPage')

@app.route("/file")
def file_page():
    return render_template('index.html', tab_name='FilePage')

@app.route('/send_clip', methods=['POST'])
def send_clip_api():
    global gl_clipboard
    # print(request.json)
    gl_clipboard = request.json['data']
    return jsonify({'status' : 'OK'})

@app.route('/get_clip', methods=['POST'])
def get_clip_api():
    global gl_clipboard
    return jsonify({'data' : gl_clipboard})


if __name__ == '__main__':
    app.run(host="0.0.0.0")
