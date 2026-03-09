from flask import Flask, request, jsonify, send_from_directory
import json, os, time

app = Flask(__name__, static_folder='public')

NOTES_FILE = '/data/notes.json'

def read_notes():
    try:
        if not os.path.exists(NOTES_FILE):
            return []
        with open(NOTES_FILE) as f:
            return json.load(f)
    except:
        return []

def write_notes(notes):
    os.makedirs(os.path.dirname(NOTES_FILE), exist_ok=True)
    with open(NOTES_FILE, 'w') as f:
        json.dump(notes, f, indent=2)

@app.route('/')
def index():
    return send_from_directory('public', 'index.html')

@app.route('/api/notes', methods=['GET'])
def get_notes():
    return jsonify(read_notes())

@app.route('/api/notes', methods=['POST'])
def add_note():
    data = request.get_json()
    title = data.get('title', '').strip()
    body  = data.get('body', '').strip()
    if not title and not body:
        return jsonify({'error': 'title or body required'}), 400

    notes = read_notes()
    note = {
        'id': hex(int(time.time() * 1000))[2:],
        'title': title,
        'body': body,
        'createdAt': int(time.time() * 1000)
    }
    notes.append(note)
    write_notes(notes)
    return jsonify(note), 201

@app.route('/api/notes/<note_id>', methods=['DELETE'])
def delete_note(note_id):
    notes = [n for n in read_notes() if n['id'] != note_id]
    write_notes(notes)
    return jsonify({'ok': True})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)