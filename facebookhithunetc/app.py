
from flask import Flask, render_template, request
import requests
import re

app = Flask(__name__)

def get_facebook_video_url(url):
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    response = requests.get(url, headers=headers)
    match = re.search(r'"playable_url":"(https:[^"]+)"', response.text)
    if match:
        return match.group(1).replace('\\u0025', '%').replace('\\/', '/')
    return None

@app.route('/', methods=['GET', 'POST'])
def index():
    video_url = None
    if request.method == 'POST':
        fb_url = request.form.get('fb_url')
        video_url = get_facebook_video_url(fb_url)
    return render_template('index.html', video_url=video_url)

if __name__ == '__main__':
    app.run(debug=True)
