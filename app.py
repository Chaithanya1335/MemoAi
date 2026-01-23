import os
import uuid
from datetime import datetime
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

# Import from backend package
from backend.config import UPLOAD_FOLDER, AUDIO_FOLDER, IMAGE_FOLDER, MEMORY_FILE
from backend.processor import (
    initialize_models, transcribe_audio, analyze_image, 
    categorize_text, get_embedding, store_memory, search_memories,
    memory
)

# Load environment variables
load_dotenv()

app = Flask(__name__, static_folder='static', template_folder='templates')
CORS(app)

@app.route('/')
def home():
    return send_from_directory('templates', 'index.html')

@app.route('/uploads/<path:filename>')
def serve_uploads(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route('/api/transcribe', methods=['POST'])
def api_transcribe():
    try:
        if 'audio' not in request.files:
            return jsonify({'error': 'No audio'}), 400
        audio_file = request.files['audio']
        filename = secure_filename(audio_file.filename)
        save_path = os.path.join(AUDIO_FOLDER, f"{uuid.uuid4()}_{filename}")
        audio_file.save(save_path)
        
        transcription = transcribe_audio(save_path)
        category = categorize_text(transcription)
        
        return jsonify({
            'transcription': transcription,
            'category': category,
            'file_path': save_path,
            'message': 'Transcribed. Confirm to store.'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/confirm-audio', methods=['POST'])
def api_confirm_audio():
    try:
        data = request.json
        transcription = data.get('transcription')
        file_path = data.get('file_path')
        
        embedding = get_embedding(f"Audio transcription: {transcription}")
        store_memory(embedding, {
            'id': str(uuid.uuid4()),
            'type': 'audio',
            'content': transcription,
            'category': data.get('category', "General"),
            'timestamp': datetime.now().isoformat()
        })
        
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
            
        return jsonify({'message': 'Memory stored successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/process-image', methods=['POST'])
def api_process_image():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No image'}), 400
        image_file = request.files['image']
        context = request.form.get('context', '')
        filename = secure_filename(image_file.filename)
        save_path = os.path.join(IMAGE_FOLDER, f"{uuid.uuid4()}_{filename}")
        image_file.save(save_path)
        
        image_description = analyze_image(save_path)
        rel_image_path = os.path.relpath(save_path, UPLOAD_FOLDER).replace('\\', '/')
        
        combined_text = f"Image description: {image_description}. Context: {context}"
        embedding = get_embedding(combined_text)
        
        store_memory(embedding, {
            'id': str(uuid.uuid4()),
            'type': 'image',
            'content': image_description,
            'context': context,
            'category': categorize_text(combined_text),
            'timestamp': datetime.now().isoformat(),
            'image_url': f"/uploads/{rel_image_path}"
        })
        
        return jsonify({
            'description': image_description,
            'message': 'Image processed successfully'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search-memories', methods=['POST'])
def api_search_memories():
    try:
        data = request.json
        query = data.get('query', '')
        type_filter = data.get('type')
        category_filter = data.get('category')
        limit = data.get('limit', 10)
        
        if not query:
            results = memory[-limit:]
            results.reverse()
        else:
            results = search_memories(query, k=100)
        
        if category_filter:
            results = [r for r in results if r.get('category') == category_filter]
        if type_filter:
            results = [r for r in results if r.get('type') == type_filter]
            
        return jsonify({
            'results': results[:limit],
            'total_found': len(results)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/delete-temp-audio', methods=['POST'])
def api_delete_temp_audio():
    try:
        data = request.json
        file_path = data.get('file_path')
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
        return jsonify({'message': 'Temp file deleted'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Initialize models before running
initialize_models()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    app.run(host='0.0.0.0', port=port, debug=False)
