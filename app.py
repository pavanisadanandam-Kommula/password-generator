# app.py

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from utils.password_generator import generate_password
from utils.strength_evaluator import evaluate_strength

app = Flask(__name__)
CORS(app)  # Allow cross-origin requests from frontend

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    length = data.get('length')
    include_upper = data.get('include_upper')
    include_lower = data.get('include_lower')
    include_numbers = data.get('include_numbers')
    include_symbols = data.get('include_symbols')
    base_text = data.get('base_text', '')

    # Validate input
    if not isinstance(length, int) or length < 8 or length > 64:
        return jsonify({'error': 'Length must be an integer between 8 and 64.'}), 400
    if not any([include_upper, include_lower, include_numbers, include_symbols]):
        return jsonify({'error': 'Select at least one character type.'}), 400
    if length < len(base_text):
        return jsonify({'error': 'Length must be at least as long as base text.'}), 400

    password = generate_password(
        length,
        include_upper,
        include_lower,
        include_numbers,
        include_symbols,
        base_text=base_text
    )
    strength_score, strength_label = evaluate_strength(password)
    stats = {
        'character_count': len(password),
        'number_count': sum(c.isdigit() for c in password),
        'symbol_count': sum(c in '!@#$%^&*' for c in password),
        'strength_score': strength_score,
        'strength_label': strength_label
    }
    return jsonify({'password': password, 'stats': stats})

if __name__ == '__main__':
    app.run(debug=True)
