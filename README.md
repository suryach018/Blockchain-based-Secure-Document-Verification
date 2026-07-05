# Blockchain-based Secure Document Verification

A Flask-based web application that leverages blockchain technology to securely verify and maintain an immutable record of document uploads. This system ensures document integrity and authenticity through cryptographic hashing and proof-of-work mechanisms.

## Features

- Document Upload and Verification: Upload documents and receive cryptographic verification
- Blockchain Implementation: SHA-256 hashing with adjustable proof-of-work difficulty
- Immutable Document Record: All verified documents are recorded on the blockchain
- File Type Validation: Support for specific file types with configurable restrictions
- RESTful API: JSON-based API endpoints for document operations
- Web Interface: User-friendly HTML templates for document verification
- Tamper Detection: Automatic validation of blockchain integrity

## Project Structure

```
Blockchain Document Verification/
├── app.py                          # Flask application and route handlers
├── blockchain.py                   # Blockchain and Block class implementations
├── config.py                       # Configuration settings
├── utils.py                        # Utility functions for hashing and validation
├── requirements.txt                # Python package dependencies
├── templates/                      # HTML templates for the web interface
│   ├── index.html                  # Home page with document upload form
│   ├── layout.html                 # Base layout template
│   └── verify.html                 # Document verification results page
└── uploads/                        # Temporary directory for uploaded files
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Steps

1. Clone the repository:
```bash
git clone https://github.com/suryach018/Blockchain-based-Secure-Document-Verification.git
cd Blockchain-based-Secure-Document-Verification
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure the application:
   - Edit `config.py` to adjust settings if needed
   - Set a strong SECRET_KEY for production use
   - Adjust BLOCKCHAIN_DIFFICULTY as needed

## Usage

### Running the Application

1. Start the Flask development server:
```bash
python app.py
```

2. Open your web browser and navigate to:
```
http://localhost:5000
```

3. Upload a document through the web interface:
   - Select a file to upload
   - Click the upload button
   - Receive document hash and blockchain confirmation

### API Endpoints

- GET `/` - Home page with upload interface
- POST `/upload` - Upload and verify a document
- GET `/chain` - View the entire blockchain
- GET `/validate` - Validate blockchain integrity

## Configuration

Edit `config.py` to customize:

- `SECRET_KEY` - Flask session encryption key (change for production)
- `DEBUG` - Debug mode (disable in production)
- `UPLOAD_FOLDER` - Directory for temporary file uploads
- `MAX_CONTENT_LENGTH` - Maximum upload file size (default: 16MB)
- `BLOCKCHAIN_DIFFICULTY` - Proof-of-work difficulty level (higher = more secure but slower)

## Technical Details

### Blockchain Architecture

- Genesis Block: Initial block with hardcoded values
- Block Structure: Index, timestamp, document hash, previous hash, nonce
- Proof-of-Work: Adjustable difficulty with leading zero requirement
- Chain Validation: Automatic verification of block integrity and chain continuity

### Security Features

- SHA-256 Hashing: Cryptographic hashing for document verification
- Proof-of-Work: Computational verification for block creation
- Immutable Chain: Tampering with any block breaks the entire chain
- File Validation: Secure filename handling and file type restrictions

## File Specifications

### app.py
Main Flask application containing:
- Route handlers for document upload and verification
- Blockchain initialization
- File upload processing
- JSON API responses

### blockchain.py
Core blockchain implementation:
- Block class with hash calculations
- Proof-of-work mechanism
- Blockchain class for chain management
- Chain validation methods

### utils.py
Utility functions:
- File hash calculation
- String hash generation
- File type validation
- Timestamp formatting

### config.py
Configuration management:
- Flask settings
- Upload configuration
- Blockchain parameters

## Dependencies

See `requirements.txt` for complete list:
- Flask - Web framework
- Werkzeug - WSGI utilities
- Other standard Python libraries

## Development

### Adding New Features

1. Extend blockchain.py for new block types
2. Add routes in app.py for new endpoints
3. Update HTML templates for UI changes
4. Test using the web interface or API

### Testing

Manual testing through the web interface:
1. Upload documents
2. Verify blockchain integrity
3. Check hash consistency
4. Validate tamper detection

## Production Deployment

For production use:

1. Set `DEBUG = False` in config.py
2. Change `SECRET_KEY` to a secure random value
3. Use a production WSGI server (Gunicorn, uWSGI)
4. Set up proper SSL/TLS certificates
5. Configure environment-specific settings
6. Implement proper logging and monitoring

Example with Gunicorn:
```bash
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## Security Considerations

- File uploads are temporarily stored and immediately deleted after processing
- Implement rate limiting for production deployment
- Use HTTPS for encrypted communication
- Implement user authentication for production systems
- Consider database integration for blockchain persistence
- Regular security audits recommended

## Limitations and Future Enhancements

- Current implementation uses in-memory storage (not persistent)
- Single-node blockchain (consider multi-node consensus for production)
- Basic file type validation (can be extended)
- No user authentication (add for multi-user systems)
- No database backend (consider adding for persistence)

## Troubleshooting

### Port Already in Use
Change the port in app.py:
```python
app.run(host='localhost', port=5001)
```

### Upload Folder Permission Error
Ensure the uploads directory exists and has proper permissions:
```bash
mkdir uploads
chmod 755 uploads
```

### Module Not Found Errors
Verify all dependencies are installed:
```bash
pip install -r requirements.txt
```

## License

This project is available under the MIT License. See LICENSE file for details.

## Author

Suryach018

Email: suryachakraborty018@gmail.com
GitHub: https://github.com/suryach018

## Contact

For questions, issues, or collaboration:
- Create an issue on GitHub
- Email: suryachakraborty018@gmail.com

## Contributing

Contributions are welcome. Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Commit with clear messages
5. Push to your fork
6. Submit a pull request

---

For more information about blockchain technology and cryptographic hashing, refer to:
- Bitcoin Whitepaper
- Ethereum Documentation
- Cryptography Standards (NIST, RFC)
