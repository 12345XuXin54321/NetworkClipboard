from flask import Flask, jsonify, render_template, request, send_file, redirect, url_for
from markupsafe import escape
import io
import time

app = Flask(__name__)


class ClipBoard:
    def __init__(self):
        self.data = ""
        self.recent_changes_ip = ""
        self.recent_changes_time = ""


gl_clipboard = ClipBoard()
gl_file = None
gl_file_name = ''


@app.route("/")
def index_page():
    return redirect(url_for('clip_page'), code=301)


@app.route("/clip")
def clip_page():
    return render_template('index.html', tab_name='ClipPage')


@app.route("/file")
def file_page():
    return render_template('index.html', tab_name='FilePage', upload_file_name=gl_file_name)


@app.route('/send_clip', methods=['POST'])
def send_clip_api():
    global gl_clipboard
    # print(request.json)
    gl_clipboard.recent_changes_ip = request.remote_addr
    gl_clipboard.recent_changes_time = time.strftime(
        "%Y-%m-%d %H:%M:%S", time.localtime())

    gl_clipboard.data = request.json['data']
    return jsonify({'status': 'OK'})


@app.route('/get_clip', methods=['POST'])
def get_clip_api():
    global gl_clipboard
    return jsonify({
        'data': gl_clipboard.data,
        'ip': gl_clipboard.recent_changes_ip,
        'time': gl_clipboard.recent_changes_time
    })


@app.route('/file', methods=['POST'])
def send_file_api():
    global gl_file
    global gl_file_name
    file = request.files['file']
    gl_file_name = file.filename
    gl_file = file.read()

    print(type(gl_file))
    return redirect(url_for('file_page'))


@app.route('/get_file')
def get_file_api():
    global gl_file
    if (gl_file == None):
        return redirect(url_for('file_page'))
    bytes_io = io.BytesIO(gl_file)
    return send_file(bytes_io, download_name=gl_file_name)


if __name__ == '__main__':
    app.run(host="0.0.0.0")
