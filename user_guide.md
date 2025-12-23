# 📖 CryptoVault - User Guide

## Table of Contents

1. [Getting Started](#getting-started)
2. [Module 1: Authentication System](#module-1-authentication-system)
3. [Module 2: Secure Messaging](#module-2-secure-messaging)
4. [Module 3: File Encryption](#module-3-file-encryption)
5. [Module 4: Blockchain Audit Trail](#module-4-blockchain-audit-trail)
6. [Advanced Usage](#advanced-usage)
7. [Troubleshooting](#troubleshooting)
8. [FAQ](#faq)

---

## Getting Started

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

# Verify installation
python -c "import cryptovault; print('CryptoVault installed successfully!')"
\`\`\`

### First Run

\`\`\`bash
# Run the demo application
python demo.py

# Or import as a library
python
>>> from cryptovault import auth, messaging, encryption, blockchain
>>> print("Ready to use!")
\`\`\`

---

## Module 1: Authentication System

### Overview

The Authentication module provides secure user registration, login with multi-factor authentication (MFA), and session management.

### 1.1 User Registration

#### Step 1: Create User Account

\`\`\`python
from cryptovault.auth import PasswordHash, TOTP

# Initialize password hasher
password_hasher = PasswordHash()

# Hash the user's password
username = "alice"
password = "SecurePassword123!"
hashed_password = password_hasher.hash_password(password)

print(f"Password hash: {hashed_password}")
# Output: $argon2id$v=19$m=65536,t=3,p=4$...
\`\`\`

**What's happening?**
- Password is hashed using **Argon2id** (memory-hard algorithm)
- Unique salt is generated automatically
- Hash takes ~200ms to compute (prevents brute force)
- Original password is never stored

#### Step 2: Setup Two-Factor Authentication (TOTP)

\`\`\`python
# Initialize TOTP
totp = TOTP()

# Generate secret key
totp_secret = totp.generate_secret()
print(f"TOTP Secret: {totp_secret}")
# Output: JBSWY3DPEHPK3PXP

# Generate QR code for authenticator app
qr_code_path = totp.generate_qr_code(
    secret=totp_secret,
    username=username,
    issuer="CryptoVault"
)
print(f"QR Code saved to: {qr_code_path}")
# Output: totp_alice.png
\`\`\`

**User Action Required:**
1. Open authenticator app (Google Authenticator, Authy, etc.)
2. Scan QR code
3. App will now generate 6-digit codes every 30 seconds

#### Step 3: Generate Backup Codes

\`\`\`python
# Generate 8 backup codes
backup_codes = totp.generate_backup_codes(count=8)

print("Save these backup codes securely:")
for i, code in enumerate(backup_codes, 1):
    print(f"{i}. {code}")

# Output:
# 1. ABCD-EFGH-IJKL-MNOP
# 2. QRST-UVWX-YZAB-CDEF
# ...
\`\`\`

**Important:** Store backup codes in a secure location (password manager, printed copy in safe). Each can be used once if you lose access to your authenticator app.

### 1.2 User Login

#### Step 1: Verify Password and TOTP

\`\`\`python
from cryptovault.auth import MFA

# Initialize MFA system
mfa = MFA(password_hasher, totp)

# User provides credentials
username = "alice"
password = "SecurePassword123!"
totp_code = "123456"  # From authenticator app

# Verify login
try:
    session_token = mfa.verify_login(
        username=username,
        password=password,
        totp_code=totp_code
    )
    print(f"Login successful! Session token: {session_token}")
except AuthenticationError as e:
    print(f"Login failed: {e}")
\`\`\`

**What's happening?**
1. **Password Verification**: Constant-time comparison against stored hash
2. **TOTP Verification**: Validates code within 30-second window (with ±1 window drift tolerance)
3. **Session Token**: HMAC-SHA256 token generated for session management
4. **Blockchain Logging**: Login event recorded in audit trail

#### Step 2: Session Management

\`\`\`python
from cryptovault.auth import SessionManager

session_mgr = SessionManager()

# Validate session token
is_valid = session_mgr.validate_token(session_token)
if is_valid:
    print("Session is valid")
else:
    print("Session expired or invalid")

# Get user from session
user_id = session_mgr.get_user_id(session_token)
print(f"User ID: {user_id}")

# Logout (invalidate session)
session_mgr.invalidate_token(session_token)
print("Logged out successfully")
\`\`\`

### 1.3 Password Reset

\`\`\`python
# Generate password reset token
reset_token = password_hasher.generate_reset_token(username)
# Send reset_token via email

# User clicks link and provides new password
new_password = "NewSecurePassword456!"
password_hasher.reset_password(
    username=username,
    reset_token=reset_token,
    new_password=new_password
)
print("Password reset successful")
\`\`\`

### 1.4 Best Practices

✅ **Password Requirements:**
- Minimum 8 characters
- Mix of uppercase, lowercase, numbers, symbols
- Not in common password lists

✅ **TOTP Security:**
- Never share secret key or QR code
- Use time-synchronized authenticator apps
- Store backup codes securely

✅ **Session Security:**
- Logout when done
- Don't share session tokens
- Sessions expire after 24 hours

---

## Module 2: Secure Messaging

### Overview

Send end-to-end encrypted messages with digital signatures for authenticity and non-repudiation.

### 2.1 Key Generation

#### Step 1: Generate Key Pairs (Alice and Bob)

\`\`\`python
from cryptovault.messaging import KeyExchange

# Alice generates her key pair
alice = KeyExchange()
alice_private = alice.private_key
alice_public = alice.public_key

print("Alice's Keys:")
print(f"Private: {alice_private.hex()[:32]}...")
print(f"Public:  {alice_public.hex()[:32]}...")

# Bob generates his key pair
bob = KeyExchange()
bob_private = bob.private_key
bob_public = bob.public_key

print("\\nBob's Keys:")
print(f"Private: {bob_private.hex()[:32]}...")
print(f"Public:  {bob_public.hex()[:32]}...")
\`\`\`

**Key Properties:**
- **Algorithm**: ECDH with Curve25519
- **Private Key**: 32 bytes (keep secret!)
- **Public Key**: 32 bytes (share freely)
- **Security**: 128-bit security level

#### Step 2: Key Exchange (Derive Shared Secret)

\`\`\`python
# Alice derives shared secret using Bob's public key
shared_secret_alice = alice.derive_shared_secret(bob_public)

# Bob derives shared secret using Alice's public key
shared_secret_bob = bob.derive_shared_secret(alice_public)

# Both should be identical
assert shared_secret_alice == shared_secret_bob
print(f"Shared secret: {shared_secret_alice.hex()[:32]}...")
\`\`\`

**Cryptographic Magic:**
- Alice computes: shared_secret = alice_private × bob_public
- Bob computes: shared_secret = bob_private × alice_public
- Both get the same result (ECDH property)!

### 2.2 Sending Encrypted Messages

#### Step 1: Encrypt Message

\`\`\`python
from cryptovault.messaging import MessageEncryption

# Initialize encryptor with shared secret
encryptor = MessageEncryption(shared_secret_alice)

# Alice's message
plaintext = "Meeting at 3pm to discuss Q4 financial strategy"

# Encrypt message
ciphertext, nonce, tag = encryptor.encrypt(plaintext)

print("Encrypted Message:")
print(f"Ciphertext: {ciphertext.hex()[:32]}...")
print(f"Nonce:      {nonce.hex()}")
print(f"Auth Tag:   {tag.hex()}")
\`\`\`

**Encryption Details:**
- **Algorithm**: AES-256-GCM
- **Key**: Derived from shared secret using HKDF
- **Nonce**: 12 bytes (unique per message)
- **Auth Tag**: 16 bytes (integrity verification)

#### Step 2: Sign Message

\`\`\`python
from cryptovault.messaging import DigitalSignature

# Initialize signer with Alice's private key
signer = DigitalSignature(alice_private)

# Sign the ciphertext
signature = signer.sign(ciphertext)

print(f"Signature: {signature.hex()[:32]}...")
\`\`\`

**Signature Properties:**
- **Algorithm**: ECDSA with secp256k1
- **Size**: 64 bytes (r, s components)
- **Purpose**: Proves Alice sent this message

#### Step 3: Send Message Bundle

\`\`\`python
# Package everything together
message_bundle = {
    "ciphertext": ciphertext.hex(),
    "nonce": nonce.hex(),
    "tag": tag.hex(),
    "signature": signature.hex(),
    "sender_public_key": alice_public.hex()
}

# Send to Bob (via network, database, etc.)
send_message(recipient="bob", bundle=message_bundle)
\`\`\`

### 2.3 Receiving and Decrypting Messages

#### Step 1: Verify Signature

\`\`\`python
# Bob receives message bundle
received_bundle = receive_message()

# Initialize verifier
signer = DigitalSignature(bob_private)

# Verify signature using Alice's public key
is_authentic = signer.verify(
    data=bytes.fromhex(received_bundle["ciphertext"]),
    signature=bytes.fromhex(received_bundle["signature"]),
    public_key=bytes.fromhex(received_bundle["sender_public_key"])
)

if not is_authentic:
    raise SecurityError("Invalid signature! Message may be tampered.")

print("✓ Signature verified - message is authentic")
\`\`\`

#### Step 2: Decrypt Message

\`\`\`python
# Derive shared secret (using Alice's public key)
shared_secret = bob.derive_shared_secret(
    bytes.fromhex(received_bundle["sender_public_key"])
)

# Initialize decryptor
decryptor = MessageEncryption(shared_secret)

# Decrypt message
plaintext = decryptor.decrypt(
    ciphertext=bytes.fromhex(received_bundle["ciphertext"]),
    nonce=bytes.fromhex(received_bundle["nonce"]),
    tag=bytes.fromhex(received_bundle["tag"])
)

print(f"Decrypted message: {plaintext}")
# Output: Meeting at 3pm to discuss Q4 financial strategy
\`\`\`

### 2.4 Message Flow Diagram

\`\`\`
Alice                                                Bob
  │                                                   │
  │ 1. Generate Key Pair                             │
  │    Private: a, Public: A                         │
  │                                                   │
  │ 2. Exchange Public Keys (A ↔ B)                  │
  │                                  B →             │
  │                              ← A                 │
  │                                                   │
  │ 3. Derive Shared Secret                          │
  │    S = a × B                                     │
  │                                                   │
  │ 4. Derive Encryption Key                         │
  │    K = HKDF(S)                                   │
  │                                                   │
  │ 5. Encrypt Message                               │
  │    C = AES-256-GCM(M, K)                         │
  │                                                   │
  │ 6. Sign Ciphertext                               │
  │    σ = ECDSA(C, a)                               │
  │                                                   │
  │ 7. Send Bundle                                   │
  │    {C, nonce, tag, σ, A} ────────────────────>   │
  │                                                   │
  │                                8. Verify σ       │
  │                                   using A        │
  │                                                   │
  │                                9. Derive S       │
  │                                   = b × A        │
  │                                                   │
  │                               10. Derive K       │
  │                                   = HKDF(S)      │
  │                                                   │
  │                               11. Decrypt C      │
  │                                   = AES-256-GCM⁻¹│
  │                                                   │
  │                               12. Read M         │
\`\`\`

---

## Module 3: File Encryption

### Overview

Encrypt files with password-based encryption and verify integrity using HMAC.

### 3.1 File Encryption

#### Step 1: Read File

\`\`\`python
from cryptovault.encryption import FileEncryption
import hashlib

# Read file
filename = "financial_report_q4.pdf"
with open(filename, 'rb') as f:
    file_data = f.read()

print(f"File size: {len(file_data)} bytes")

# Compute original file hash
original_hash = hashlib.sha256(file_data).hexdigest()
print(f"Original SHA-256: {original_hash}")
\`\`\`

#### Step 2: Derive Encryption Keys

\`\`\`python
# Initialize file encryptor
file_crypto = FileEncryption()

# User provides password
password = "StrongPassword123!"

# Derive master key using PBKDF2
master_key, salt = file_crypto.derive_master_key(password)

print(f"Salt: {salt.hex()}")
print(f"Master Key: {master_key.hex()[:32]}...")
\`\`\`

**Key Derivation:**
- **Algorithm**: PBKDF2-HMAC-SHA256
- **Iterations**: 100,000 (takes ~100ms)
- **Salt**: 32 bytes (unique per file)
- **Output**: 32-byte master key

#### Step 3: Generate File Encryption Key (FEK)

\`\`\`python
# Generate random FEK
fek = file_crypto.generate_fek()
print(f"FEK: {fek.hex()}")
\`\`\`

**Why FEK?**
- Allows password change without re-encrypting entire file
- FEK is encrypted with master key
- File is encrypted with FEK

#### Step 4: Encrypt File

\`\`\`python
# Encrypt file data with FEK
encrypted_data, nonce, tag = file_crypto.encrypt_data(
    data=file_data,
    key=fek
)

print(f"Encrypted size: {len(encrypted_data)} bytes")
print(f"Nonce: {nonce.hex()}")
print(f"Auth Tag: {tag.hex()}")
\`\`\`

#### Step 5: Encrypt FEK

\`\`\`python
# Encrypt FEK with master key
encrypted_fek, fek_nonce, fek_tag = file_crypto.encrypt_fek(
    fek=fek,
    master_key=master_key
)

print(f"Encrypted FEK: {encrypted_fek.hex()}")
\`\`\`

#### Step 6: Generate HMAC

\`\`\`python
# Compute integrity tag
hmac_tag = file_crypto.compute_hmac(encrypted_data, master_key)
print(f"HMAC: {hmac_tag.hex()}")
\`\`\`

#### Step 7: Save Encrypted File

\`\`\`python
# Combine all components
encrypted_file = {
    "encrypted_data": encrypted_data,
    "encrypted_fek": encrypted_fek,
    "salt": salt,
    "nonce": nonce,
    "fek_nonce": fek_nonce,
    "data_tag": tag,
    "fek_tag": fek_tag,
    "hmac": hmac_tag,
    "original_hash": original_hash,
    "filename": filename
}

# Save to disk
file_crypto.save_encrypted_file(
    encrypted_file,
    f"{filename}.encrypted"
)
print(f"File encrypted and saved as {filename}.encrypted")
\`\`\`

### 3.2 File Decryption

#### Step 1: Load Encrypted File

\`\`\`python
# Load encrypted file
encrypted_file = file_crypto.load_encrypted_file(
    f"{filename}.encrypted"
)
\`\`\`

#### Step 2: Verify Integrity

\`\`\`python
# Verify HMAC before decryption
password = "StrongPassword123!"
master_key = file_crypto.derive_master_key_from_salt(
    password,
    encrypted_file["salt"]
)

is_valid = file_crypto.verify_hmac(
    data=encrypted_file["encrypted_data"],
    hmac=encrypted_file["hmac"],
    key=master_key
)

if not is_valid:
    raise SecurityError("File integrity check failed! File may be tampered.")

print("✓ Integrity verified")
\`\`\`

#### Step 3: Decrypt FEK

\`\`\`python
# Decrypt FEK using master key
fek = file_crypto.decrypt_fek(
    encrypted_fek=encrypted_file["encrypted_fek"],
    master_key=master_key,
    nonce=encrypted_file["fek_nonce"],
    tag=encrypted_file["fek_tag"]
)
\`\`\`

#### Step 4: Decrypt File Data

\`\`\`python
# Decrypt file data using FEK
decrypted_data = file_crypto.decrypt_data(
    encrypted_data=encrypted_file["encrypted_data"],
    key=fek,
    nonce=encrypted_file["nonce"],
    tag=encrypted_file["data_tag"]
)
\`\`\`

#### Step 5: Verify Original Hash

\`\`\`python
# Verify hash matches original
decrypted_hash = hashlib.sha256(decrypted_data).hexdigest()

if decrypted_hash != encrypted_file["original_hash"]:
    raise SecurityError("Hash mismatch! Decryption failed.")

print("✓ Hash verified - decryption successful")

# Save decrypted file
output_filename = encrypted_file["filename"]
with open(output_filename, 'wb') as f:
    f.write(decrypted_data)

print(f"File decrypted and saved as {output_filename}")
\`\`\`

### 3.3 Key Hierarchy Diagram

\`\`\`
                    Password
                       │
              ┌────────▼────────┐
              │  PBKDF2-HMAC   │
              │  100k iterations│
              │  + Salt (32B)   │
              └────────┬────────┘
                       │
                 Master Key (32B)
                       │
          ┌────────────┼────────────┐
          │                         │
    Encrypts FEK              Computes HMAC
          │                         │
   ┌──────▼──────┐           ┌─────▼──────┐
   │ Encrypted   │           │   HMAC     │
   │    FEK      │           │    Tag     │
   └──────┬──────┘           └────────────┘
          │
     Decrypt FEK
          │
   ┌──────▼──────┐
   │    FEK      │
   │   (32B)     │
   └──────┬──────┘
          │
    Encrypts File
          │
   ┌──────▼──────┐
   │  Encrypted  │
   │  File Data  │
   └─────────────┘
\`\`\`

---

## Module 4: Blockchain Audit Trail

### Overview

Maintain an immutable audit log of all system events using blockchain technology.

### 4.1 Initialize Blockchain

\`\`\`python
from cryptovault.blockchain import Blockchain

# Create blockchain
blockchain = Blockchain()

# Genesis block is created automatically
print(f"Blockchain initialized with {len(blockchain)} blocks")
# Output: Blockchain initialized with 1 blocks
\`\`\`

### 4.2 Add Events to Blockchain

#### Example 1: User Registration

\`\`\`python
# Log user registration
blockchain.add_block({
    "event": "USER_REGISTERED",
    "user_id": "alice",
    "email": "alice@example.com",
    "timestamp": "2025-12-23T10:30:00Z",
    "ip_address": "192.168.1.100"
})

print(f"Block added. Chain length: {len(blockchain)}")
\`\`\`

#### Example 2: User Login

\`\`\`python
# Log user login
blockchain.add_block({
    "event": "USER_LOGIN",
    "user_id": "alice",
    "mfa_used": True,
    "timestamp": "2025-12-23T11:00:00Z",
    "ip_address": "192.168.1.100",
    "user_agent": "Mozilla/5.0..."
})
\`\`\`

#### Example 3: Message Sent

\`\`\`python
# Log message sending
blockchain.add_block({
    "event": "MESSAGE_SENT",
    "sender": "alice",
    "recipient": "bob",
    "message_hash": "a3f2b1c4...",
    "encrypted": True,
    "signed": True,
    "timestamp": "2025-12-23T11:15:00Z"
})
\`\`\`

#### Example 4: File Encrypted

\`\`\`python
# Log file encryption
blockchain.add_block({
    "event": "FILE_ENCRYPTED",
    "user_id": "alice",
    "filename": "financial_report_q4.pdf",
    "file_hash": "9c8e7d5a...",
    "size_bytes": 2458624,
    "timestamp": "2025-12-23T11:30:00Z"
})
\`\`\`

### 4.3 View Blockchain

\`\`\`python
# View all blocks
for block in blockchain:
    print(f"Block #{block.index}")
    print(f"  Hash: {block.hash}")
    print(f"  Previous: {block.previous_hash}")
    print(f"  Timestamp: {block.timestamp}")
    print(f"  Data: {block.data}")
    print(f"  Merkle Root: {block.merkle_root}")
    print()
\`\`\`

### 4.4 Verify Blockchain Integrity

\`\`\`python
# Verify entire chain
is_valid = blockchain.verify_chain()

if is_valid:
    print("✓ Blockchain integrity verified")
    print("  - All hashes valid")
    print("  - All links intact")
    print("  - No tampering detected")
else:
    print("✗ Blockchain integrity compromised!")
\`\`\`

### 4.5 Generate Merkle Proof

\`\`\`python
# Generate proof for specific transaction
block_index = 5
transaction_index = 0

proof = blockchain.generate_merkle_proof(
    block_index=block_index,
    transaction_index=transaction_index
)

print("Merkle Proof:")
print(f"  Root: {proof['root']}")
print(f"  Leaf: {proof['leaf']}")
print(f"  Path: {proof['path']}")
\`\`\`

### 4.6 Verify Merkle Proof

\`\`\`python
# Verify proof
is_proof_valid = blockchain.verify_merkle_proof(proof)

if is_proof_valid:
    print("✓ Merkle proof valid")
    print("  Transaction is part of the blockchain")
else:
    print("✗ Merkle proof invalid")
\`\`\`

### 4.7 Block Structure Diagram

\`\`\`
Block #5
├── Index: 5
├── Timestamp: 1703345678901
├── Data:
│   └── {
│         "event": "MESSAGE_SENT",
│         "sender": "alice",
│         "recipient": "bob",
│         ...
│       }
├── Previous Hash: 0000abc123...  ← Links to Block #4
├── Merkle Root: 789def456...     ← Root of transaction tree
├── Nonce: 45678                  ← Proof-of-work
└── Hash: 0000bcd234...           ← SHA-256 hash
          (Leading zeros = difficulty)
\`\`\`

---

## Advanced Usage

### Batch Operations

\`\`\`python
# Encrypt multiple files
files = ["file1.pdf", "file2.docx", "file3.xlsx"]
password = "SecurePassword123!"

for filename in files:
    encrypted = file_crypto.encrypt_file(filename, password)
    blockchain.add_block({
        "event": "FILE_ENCRYPTED",
        "filename": filename,
        "hash": encrypted["hash"]
    })
    print(f"✓ {filename} encrypted")
\`\`\`

### Export Blockchain

\`\`\`python
import json

# Export to JSON
blockchain_data = blockchain.to_json()
with open('blockchain_export.json', 'w') as f:
    json.dump(blockchain_data, f, indent=2)

print("Blockchain exported to blockchain_export.json")
\`\`\`

### Import Blockchain

\`\`\`python
# Import from JSON
with open('blockchain_export.json', 'r') as f:
    blockchain_data = json.load(f)

blockchain = Blockchain.from_json(blockchain_data)
print(f"Blockchain imported with {len(blockchain)} blocks")
\`\`\`

---

## Troubleshooting

### Common Issues

#### Issue: "Invalid TOTP code"

**Cause**: Time synchronization issue

**Solution:**
\`\`\`python
# Check time offset
import time
from cryptovault.auth import TOTP

totp = TOTP()
current_time = int(time.time())
expected_code = totp.generate_code(secret, current_time)

# Try codes with time drift
for offset in [-1, 0, 1]:  # ±30 seconds
    code = totp.generate_code(secret, current_time + offset * 30)
    print(f"Time offset {offset*30}s: {code}")
\`\`\`

#### Issue: "File decryption failed"

**Cause**: Wrong password or corrupted file

**Solution:**
\`\`\`python
# Verify HMAC first
try:
    is_valid = file_crypto.verify_hmac(encrypted_file)
    if not is_valid:
        print("File is corrupted or tampered")
    else:
        print("Password is incorrect")
except Exception as e:
    print(f"Error: {e}")
\`\`\`

#### Issue: "Blockchain verification failed"

**Cause**: Tampered block

**Solution:**
\`\`\`python
# Find tampered block
for i in range(1, len(blockchain)):
    current = blockchain[i]
    previous = blockchain[i-1]
    
    # Check hash
    calculated_hash = blockchain.calculate_hash(current)
    if calculated_hash != current.hash:
        print(f"Block {i} hash mismatch!")
    
    # Check link
    if current.previous_hash != previous.hash:
        print(f"Block {i} link broken!")
\`\`\`

---

## FAQ

### Q1: Can I use CryptoVault in production?

**A:** CryptoVault uses industry-standard cryptographic algorithms and follows security best practices. However, we recommend:
- Conducting a security audit
- Penetration testing
- Code review by security experts

### Q2: How secure is Argon2id?

**A:** Argon2id won the Password Hashing Competition and is recommended by OWASP. With our configuration:
- Brute force: ~200ms per attempt
- 64MB memory per hash (GPU-resistant)
- Would take billions of years to crack

### Q3: What if I lose my authenticator app?

**A:** Use your backup codes! Each code can be used once. If you've lost both, contact an administrator for account recovery.

### Q4: Can I change my password without re-encrypting files?

**A:** Yes! Files are encrypted with FEK (File Encryption Key), which is encrypted with your password. Changing password only re-encrypts the FEK, not the entire file.

### Q5: Is the blockchain truly immutable?

**A:** In our implementation, blocks are linked with hashes making tampering detectable. However, anyone with database access could modify it. For production:
- Use distributed consensus (multiple nodes)
- Implement proper access controls
- Regular integrity checks

### Q6: What happens if a block is tampered with?

**A:** The `verify_chain()` function will detect it immediately because:
- The block's hash won't match its contents
- The next block's `previous_hash` won't match
- The Merkle proof will fail

### Q7: Can quantum computers break this encryption?

**A:** Current quantum computers cannot break AES-256 or SHA-256. However:
- ECDH and ECDSA are vulnerable to quantum attacks (Shor's algorithm)
- We plan to add post-quantum cryptography (Kyber, Dilithium)
- Migration path available in future versions

### Q8: How do I backup my data securely?

**A:**
\`\`\`bash
# Backup encrypted files
cp -r data/ backup/data_$(date +%Y%m%d)/

# Backup blockchain
cp blockchain.json backup/blockchain_$(date +%Y%m%d).json

# Backup with GPG encryption
tar czf - data/ blockchain.json | gpg -c > backup.tar.gz.gpg
\`\`\`

---

## Additional Resources

- **Architecture**: [architecture.md](architecture.md)
- **Security Analysis**: [security_analysis.md](security_analysis.md)
- **API Reference**: [API Documentation](https://docs.cryptovault.dev)
- **Support**: team@cryptovault.dev

---

**Document Version**: 1.0  
**Last Updated**: December 2025  
**Authors**: CryptoVault Team
