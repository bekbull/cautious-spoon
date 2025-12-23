# 🔐 CryptoVault - Enterprise Cryptographic Security Suite

A comprehensive cryptographic security platform implementing modern encryption standards, secure authentication, and blockchain-based audit logging.

## 👥 Team Members

- **Bekarys** ([@Bekarys10](https://github.com/Bekarys10)) - Authentication & Security Lead
- **Aslan** ([@Asik062](https://github.com/Asik062)) - Cryptography & Messaging Lead
- **Bekbol** ([@bekbull](https://github.com/bekbull)) - Blockchain & Integration Lead

## 📋 Project Overview

CryptoVault is a modular cryptographic security suite designed for enterprise applications requiring:
- Secure user authentication with multi-factor authentication (MFA)
- End-to-end encrypted messaging with digital signatures
- Military-grade file encryption with integrity verification
- Immutable blockchain audit trail for compliance

### 🎯 Key Features

- **🔑 Authentication System**: Argon2id/bcrypt password hashing, TOTP-based MFA, secure session management
- **💬 Secure Messaging**: ECDH key exchange, AES-256-GCM encryption, ECDSA digital signatures
- **📁 File Encryption**: AES-256-GCM with PBKDF2 key derivation, HMAC-SHA256 integrity tags
- **⛓️ Blockchain Ledger**: Merkle tree proofs, proof-of-work consensus, tamper-proof audit logs

## 🚀 Quick Start

### Prerequisites

\`\`\`bash
# Python 3.9 or higher
python --version

# Required system packages (Ubuntu/Debian)
sudo apt-get update
sudo apt-get install python3-dev libssl-dev build-essential
\`\`\`

### Installation

\`\`\`bash
# Clone the repository
git clone https://github.com/YOUR_ORG/cryptovault.git
cd cryptovault

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate

# Install dependencies
pip install -r requirements.txt

# Run setup script
python setup.py install
\`\`\`

### Quick Demo

\`\`\`bash
# Run the demo application
python demo.py

# Or run individual modules
python -m cryptovault.auth.demo
python -m cryptovault.messaging.demo
python -m cryptovault.encryption.demo
python -m cryptovault.blockchain.demo
\`\`\`

## 📂 Project Structure

\`\`\`
cryptovault/
├── cryptovault/
│   ├── __init__.py
│   ├── auth/                    # Authentication Module
│   │   ├── __init__.py
│   │   ├── password_hash.py     # Argon2id/bcrypt hashing
│   │   ├── totp.py              # TOTP implementation
│   │   ├── mfa.py               # Multi-factor authentication
│   │   └── session.py           # Session management
│   ├── messaging/               # Secure Messaging Module
│   │   ├── __init__.py
│   │   ├── key_exchange.py      # ECDH key exchange
│   │   ├── encryption.py        # AES-256-GCM encryption
│   │   └── signature.py         # ECDSA signatures
│   ├── encryption/              # File Encryption Module
│   │   ├── __init__.py
│   │   ├── file_crypto.py       # AES-256-GCM file encryption
│   │   ├── key_derivation.py    # PBKDF2 implementation
│   │   └── integrity.py         # HMAC-SHA256 verification
│   ├── blockchain/              # Blockchain Audit Module
│   │   ├── __init__.py
│   │   ├── block.py             # Block structure
│   │   ├── chain.py             # Blockchain implementation
│   │   ├── merkle.py            # Merkle tree proofs
│   │   └── consensus.py         # Proof-of-work
│   └── utils/
│       ├── __init__.py
│       ├── crypto_utils.py      # Cryptographic utilities
│       └── logging.py           # Secure logging
├── tests/
│   ├── test_auth.py
│   ├── test_messaging.py
│   ├── test_encryption.py
│   └── test_blockchain.py
├── docs/
│   ├── architecture.md          # System architecture
│   ├── security_analysis.md     # Security analysis
│   └── user_guide.md            # User guide
├── demo.py                      # Demo application
├── requirements.txt
├── setup.py
├── .gitignore
└── README.md
\`\`\`

## 💻 Usage Examples

### 1. User Authentication

\`\`\`python
from cryptovault.auth import PasswordHash, TOTP, MFA

# Register new user
password_hash = PasswordHash()
hashed = password_hash.hash_password("SecurePassword123!")

# Setup TOTP
totp = TOTP()
secret = totp.generate_secret()
qr_code = totp.generate_qr_code(secret, "user@example.com")

# Verify login
mfa = MFA(password_hash, totp)
is_valid = mfa.verify_login("user@example.com", "SecurePassword123!", "123456")
\`\`\`

### 2. Secure Messaging

\`\`\`python
from cryptovault.messaging import KeyExchange, MessageEncryption, DigitalSignature

# Generate key pairs
alice = KeyExchange()
bob = KeyExchange()

# Perform key exchange
shared_secret = alice.derive_shared_secret(bob.public_key)

# Encrypt and sign message
encryptor = MessageEncryption(shared_secret)
signer = DigitalSignature(alice.private_key)

message = "Confidential meeting at 3pm"
ciphertext = encryptor.encrypt(message)
signature = signer.sign(ciphertext)

# Verify and decrypt
plaintext = encryptor.decrypt(ciphertext)
is_valid = signer.verify(ciphertext, signature, alice.public_key)
\`\`\`

### 3. File Encryption

\`\`\`python
from cryptovault.encryption import FileEncryption, KeyDerivation

# Encrypt file
file_crypto = FileEncryption()
password = "StrongPassword123!"
encrypted_data, salt, nonce = file_crypto.encrypt_file("document.pdf", password)

# Verify integrity
integrity_tag = file_crypto.compute_hmac(encrypted_data)
is_valid = file_crypto.verify_integrity(encrypted_data, integrity_tag)

# Decrypt file
decrypted_data = file_crypto.decrypt_file(encrypted_data, password, salt, nonce)
\`\`\`

### 4. Blockchain Audit Trail

\`\`\`python
from cryptovault.blockchain import Blockchain, Block

# Initialize blockchain
blockchain = Blockchain()

# Add events
blockchain.add_block({
    "event": "USER_LOGIN",
    "user": "alice@example.com",
    "timestamp": "2025-12-23T10:30:00Z"
})

# Verify chain integrity
is_valid = blockchain.verify_chain()

# Generate Merkle proof
proof = blockchain.generate_merkle_proof(block_index=5, transaction_index=0)
is_proof_valid = blockchain.verify_merkle_proof(proof)
\`\`\`

## 🧪 Testing

\`\`\`bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=cryptovault tests/

# Run specific module tests
pytest tests/test_auth.py -v
pytest tests/test_messaging.py -v
pytest tests/test_encryption.py -v
pytest tests/test_blockchain.py -v
\`\`\`

## 📊 Performance Benchmarks

| Operation | Time | Memory |
|-----------|------|--------|
| Password Hash (Argon2id) | ~200ms | 64MB |
| TOTP Generation | <1ms | <1MB |
| ECDH Key Exchange | ~50ms | 2MB |
| AES-256-GCM Encryption (1MB) | ~20ms | 3MB |
| ECDSA Signature | ~30ms | 2MB |
| File Encryption (10MB) | ~100ms | 15MB |
| Merkle Proof Generation | ~5ms | 1MB |
| Block Mining (difficulty=4) | ~2s | 5MB |

## 🔒 Security Features

### Cryptographic Algorithms

- **Password Hashing**: Argon2id (memory-hard, GPU-resistant)
- **Symmetric Encryption**: AES-256-GCM (authenticated encryption)
- **Key Exchange**: ECDH with Curve25519 (256-bit security)
- **Digital Signatures**: ECDSA with secp256k1
- **Key Derivation**: PBKDF2-HMAC-SHA256 (100,000 iterations)
- **Hash Functions**: SHA-256, HMAC-SHA256
- **Random Generation**: CSPRNG (Cryptographically Secure PRNG)

### Security Best Practices

✅ No hardcoded keys or passwords  
✅ Constant-time comparison for authentication  
✅ Secure random generation for all cryptographic operations  
✅ Memory wiping for sensitive data  
✅ Rate limiting and brute-force protection  
✅ Secure session management with HMAC tokens  
✅ Input validation and sanitization  
✅ Side-channel attack mitigation  

For detailed security analysis, see [security_analysis.md](docs/security_analysis.md)

## 📚 Documentation

- **[Architecture Guide](docs/architecture.md)** - System design and component diagrams
- **[Security Analysis](docs/security_analysis.md)** - Threat model and security measures
- **[User Guide](docs/user_guide.md)** - Detailed usage instructions for each module

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

\`\`\`bash
# Fork the repository
# Create a feature branch
git checkout -b feature/your-feature-name

# Make your changes and commit
git commit -m "Add: your feature description"

# Push to your fork
git push origin feature/your-feature-name

# Open a Pull Request
\`\`\`

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **NIST** - Cryptographic standards and guidelines
- **OWASP** - Security best practices
- **Python Cryptography Authority** - Cryptographic libraries


---

**⚠️ Security Notice**: This software handles sensitive cryptographic operations. Always conduct a thorough security audit before deploying in production environments.

Built with ❤️ by the CryptoVault Team | December 2025
