from flask import Flask, render_template, request, jsonify, redirect
from blockchain import Blockchain
from utils import allowed_file, calculate_file_hash, calculate_string_hash, format_timestamp
from config import Config
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config.from_object(Config)

# Initialize blockchain
blockchain = Blockchain(difficulty=Config.BLOCKCHAIN_DIFFICULTY)

@app.route('/')
def index():
    """Home page - Document upload"""
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_document():
    """Handle document upload and add to blockchain"""
    if 'file' not in request.files:
        return jsonify({'success': False, 'message': 'No file provided'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({'success': False, 'message': 'No file selected'}), 400
    
    if not allowed_file(file.filename):
        return jsonify({'success': False, 'message': 'File type not allowed'}), 400
    
    try:
        # Save file temporarily
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Calculate file hash
        document_hash = calculate_file_hash(filepath)
        
        # Add to blockchain
        block = blockchain.add_block(document_hash)
        
        # Clean up uploaded file
        os.remove(filepath)
        
        return jsonify({
            'success': True,
            'message': 'Document verified and added to blockchain',
            'document_hash': document_hash,
            'block_index': block.index,
            'block_hash': block.hash,
            'timestamp': block.timestamp
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/verify', methods=['GET', 'POST'])
def verify():
    """Verify document page"""
    if request.method == 'POST':
        document_hash = request.form.get('document_hash', '').strip()
        
        if not document_hash:
            return jsonify({'success': False, 'message': 'Please enter a document hash'}), 400
        
        result = blockchain.verify_document(document_hash)
        
        if result['verified']:
            result['timestamp_formatted'] = format_timestamp(result['timestamp'])
            return jsonify({
                'success': True,
                'verified': True,
                'data': result
            }), 200
        else:
            return jsonify({
                'success': True,
                'verified': False,
                'message': 'Document not found in blockchain'
            }), 200
    
    return render_template('verify.html')

@app.route('/api/blockchain', methods=['GET'])
def get_blockchain():
    """API endpoint to retrieve entire blockchain"""
    return jsonify({
        'chain': blockchain.get_chain_data(),
        'is_valid': blockchain.is_chain_valid(),
        'length': len(blockchain.chain)
    }), 200

@app.route('/api/blockchain/validate', methods=['GET'])
def validate_blockchain():
    """API endpoint to validate blockchain integrity"""
    is_valid = blockchain.is_chain_valid()
    return jsonify({
        'valid': is_valid,
        'message': 'Blockchain is valid' if is_valid else 'Blockchain has been tampered with'
    }), 200

@app.route('/blockchain', methods=['GET'])
def view_blockchain():
    """View blockchain in human-readable format"""
    chain_data = blockchain.get_chain_data()
    for block in chain_data:
        block['timestamp_formatted'] = format_timestamp(block['timestamp'])
    
    return render_template('layout.html', chain=chain_data, is_valid=blockchain.is_chain_valid())

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500

if __name__ == '__main__':
    app.run(debug=Config.DEBUG, port=5000)