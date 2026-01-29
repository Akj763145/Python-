from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'media'

# Ensure media folder exists
os.makedirs('media', exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/media/<path:filename>')
def serve_media(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/api/media')
def list_media():
    media_folder = app.config['UPLOAD_FOLDER']
    files = []
    if os.path.exists(media_folder):
        for f in os.listdir(media_folder):
            filepath = os.path.join(media_folder, f)
            if os.path.isfile(filepath):
                ext = f.split('.')[-1].lower()
                if ext in ['mp4', 'webm', 'ogg', 'mov']:
                    files.append({'name': f, 'type': 'video'})
                elif ext in ['mp3', 'wav', 'ogg', 'flac', 'm4a']:
                    files.append({'name': f, 'type': 'audio'})
    return {'files': files}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
