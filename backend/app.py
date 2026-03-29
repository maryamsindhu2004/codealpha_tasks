from flask import Flask, request, jsonify
from flask_cors import CORS
from nlp_engine import FAQEngine
import os

app = Flask(__name__)
# Enable CORS for frontend integration
CORS(app)

# Load the NLP engine
current_dir = os.path.dirname(os.path.abspath(__file__))
faq_path = os.path.join(current_dir, 'faqs.json')
npc_engine = FAQEngine(faq_path)

@app.route('/ask', methods=['POST'])
def ask():
    data = request.get_json()
    if not data or 'question' not in data:
        return jsonify({'error': 'No question provided'}), 400
    
    question = data['question']
    response = npc_engine.get_response(question)
    
    return jsonify({'response': response})

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    # Running on 5000 by default
    app.run(host='0.0.0.0', port=5000, debug=True)
