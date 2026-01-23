# MemoAI - Intelligent Personal Memory Assistant

MemoAI is an intelligent personal memory assistant that helps you capture, organize, and retrieve your thoughts, conversations, and experiences. Using advanced AI technology including speech recognition, natural language processing, and computer vision, MemoAI transforms your voice notes and images into searchable, categorized memories.

## Features

- **Voice Transcription**: Convert your spoken thoughts into text using state-of-the-art speech recognition technology (Whisper AI)
- **Smart Categorization**: Automatically categorize your thoughts into relevant topics like Daily Life, Work, Learning, and more
- **Visual Memory**: Capture and store visual information linked to your voice notes for comprehensive memory keeping
- **Intelligent Search**: Find any memory using natural language queries with our semantic search technology

## Technologies Used

- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Backend**: Python Flask server
- **AI Models**: 
  - OpenAI's Whisper for speech-to-text
  - Google's Gemini for text analysis and categorization
  - Sentence Transformers for embeddings
- **Database**: FAISS for vector storage and semantic search
- **Architecture**: Modular design with clean separation of concerns

## Installation

1. Clone or download this repository
2. Install the required Python packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up your environment variables by creating a `.env` file:
   ```
   Gemini_api_key=your_actual_api_key_here
   ```
4. Make sure you have Node.js installed if you plan to enhance the frontend further

## Usage

1. Start the server:
   ```bash
   python app.py
   ```
2. Open your browser and navigate to `http://localhost:5000`
3. Use the interactive interface to:
   - Record or upload audio files for transcription
   - Upload images with contextual descriptions
   - Search through your stored memories using natural language

## How to Use MemoAI

1. **Record or Upload Audio**: Click the microphone to record a voice note or upload an audio file to convert speech to text.
2. **Process Images**: Upload images with contextual descriptions to create visual memories.
3. **Automatic Categorization**: Your content is automatically categorized for easy retrieval.
4. **Search Intelligently**: Use natural language to search through your stored memories.
5. **Organize Thoughts**: Review and manage your memories in one place.

## Architecture

The application follows a modular architecture:

- `index.html`: Main page structure with responsive design
- `styles.css`: Modern styling with gradient backgrounds and glass-morphism effects
- `script.js`: Client-side interactions and API calls
- `api.py`: Backend API endpoints for AI processing (legacy/ref)
- `app.py`: Main Flask server to serve static files and API

## API Endpoints

- `POST /api/transcribe`: Handle audio transcription
- `POST /api/process-image`: Process images with context
- `POST /api/search-memories`: Search stored memories
- `GET /api/status`: Check server status

## Contributing

Feel free to fork this repository and submit pull requests. For major changes, please open an issue first to discuss what you would like to change.

## License

This project is open source and available under the MIT License.