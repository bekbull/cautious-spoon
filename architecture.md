# 🏗️ CryptoVault - System Architecture

## Table of Contents

1. [System Overview](#system-overview)
2. [Architecture Patterns](#architecture-patterns)
3. [Module Design](#module-design)
4. [Data Flow](#data-flow)
5. [Security Architecture](#security-architecture)
6. [Deployment Architecture](#deployment-architecture)

---

## System Overview

CryptoVault follows a modular, layered architecture designed for security, scalability, and maintainability.

### High-Level Architecture

\`\`\`
┌─────────────────────────────────────────────────────────────────┐
│                         User Interface Layer                     │
│                    (CLI / Web Interface / API)                   │
└───────────────────┬──────────────────────┬──────────────────────┘
                    │                      │
         ┌──────────▼──────────┐   ┌──────▼──────────┐
         │  Authentication     │   │   Application   │
         │     Manager         │   │     Controller  │
         └──────────┬──────────┘   └──────┬──────────┘
                    │                      │
┌───────────────────┴──────────────────────┴────────────────────────┐
│                         Business Logic Layer                       │
├────────────┬────────────┬────────────┬──────────────────────────┤
│   Auth     │ Messaging  │ Encryption │      Blockchain          │
│   Module   │   Module   │   Module   │       Module             │
└────────────┴────────────┴────────────┴──────────────────────────┘
                    │
┌───────────────────┴────────────────────────────────────────────────┐
│                      Cryptography Core Layer                       │
├──────────┬──────────┬──────────┬──────────┬────────────────────┤
│ Password │   ECDH   │  AES-GCM │  ECDSA   │  Hash Functions    │
│ Hashing  │ Key Ex.  │ Encrypt  │ Signing  │  (SHA-256, HMAC)   │
└──────────┴──────────┴──────────┴──────────┴────────────────────┘
                    │
┌───────────────────┴────────────────────────────────────────────────┐
│                       Data Persistence Layer                       │
├──────────────────────┬─────────────────────┬──────────────────────┤
│   User Database      │   Encrypted Files   │   Blockchain Ledger  │
│   (Hashed Passwords) │   (Local/Cloud)     │   (Immutable Log)    │
└──────────────────────┴─────────────────────┴──────────────────────┘
\`\`\`

---

## Architecture Patterns

### 1. Layered Architecture

Each layer has specific responsibilities:

- **Presentation Layer**: User interfaces (CLI, Web, API)
- **Business Logic Layer**: Core application modules
- **Cryptography Layer**: All cryptographic operations
- **Data Layer**: Persistent storage and retrieval

### 2. Modular Design

Each module is independent and can be used standalone:

\`\`\`
cryptovault/
├── auth/          # Authentication Module (Independent)
├── messaging/     # Secure Messaging Module (Independent)
├── encryption/    # File Encryption Module (Independent)
└── blockchain/    # Blockchain Audit Module (Independent)
\`\`\`

### 3. Dependency Injection

Modules receive dependencies through constructors:

\`\`\`python
class MFA:
    def __init__(self, password_hasher, totp_validator):
        self.password_hasher = password_hasher
        self.totp_validator = totp_validator
\`\`\`

---

## Module Design

### 1. Authentication Module

\`\`\`
┌─────────────────────────────────────────────────────────┐
│              Authentication Module                      │
├───────────────────┬─────────────────┬──────────────────┤
│  Password Hash    │      TOTP       │       MFA        │
│                   │                 │                  │
│ • Argon2id hash   │ • Generate      │ • Verify login   │
│ • bcrypt hash     │   secret        │ • Create session │
│ • Verify password │ • Generate QR   │ • Validate token │
│ • Salt generation │ • Verify code   │ • Rate limiting  │
└───────────────────┴─────────────────┴──────────────────┘
         │                   │                  │
         └───────────────────┴──────────────────┘
                             │
                    ┌────────▼────────┐
                    │  Session Store  │
                    │  (HMAC Tokens)  │
                    └─────────────────┘
\`\`\`

**Key Components:**

1. **PasswordHash**
   - Argon2id: Memory-hard, GPU-resistant
   - bcrypt: Time-tested fallback
   - Secure salt generation (CSPRNG)

2. **TOTP (Time-based One-Time Password)**
   - RFC 6238 compliant
   - Base32 secret encoding
   - QR code generation for easy setup
   - 30-second time window with drift tolerance

3. **MFA (Multi-Factor Authentication)**
   - Combines password + TOTP
   - Constant-time comparison
   - Rate limiting (max 5 attempts per minute)
   - Session token generation (HMAC-SHA256)

**Data Flow:**

\`\`\`
Registration:
User → Password → Argon2id Hash → Store Hash
                → TOTP Secret → Generate QR → Display to User

Login:
User → Password + TOTP Code
     → Verify Password (constant-time)
     → Verify TOTP Code (30s window)
     → Generate Session Token (HMAC-SHA256)
     → Log to Blockchain
\`\`\`

---

### 2. Secure Messaging Module

\`\`\`
┌──────────────────────────────────────────────────────────────┐
│              Secure Messaging Module                         │
├─────────────────┬────────────────────┬──────────────────────┤
│  Key Exchange   │     Encryption     │  Digital Signature   │
│                 │                    │                      │
│ • Generate keys │ • AES-256-GCM      │ • ECDSA signing      │
│ • ECDH exchange │ • HKDF derivation  │ • Signature verify   │
│ • Curve25519    │ • Nonce generation │ • Public key verify  │
└─────────────────┴────────────────────┴──────────────────────┘
\`\`\`

**Encryption Process:**

\`\`\`
Alice                                                    Bob
  │                                                       │
  │ 1. Generate Key Pair                                 │
  │    (ECDH - Curve25519)                               │
  │                                                       │
  │ 2. Exchange Public Keys  ────────────────────────>   │
  │                                                       │
  │ 3. Derive Shared Secret                              │
  │    (ECDH: Alice_Private + Bob_Public)                │
  │                                                       │
  │ 4. HKDF Key Derivation                               │
  │    (Shared Secret → Encryption Key)                  │
  │                                                       │
  │ 5. Encrypt Message                                   │
  │    (AES-256-GCM + nonce + auth tag)                  │
  │                                                       │
  │ 6. Sign Ciphertext                                   │
  │    (ECDSA with Alice's private key)                  │
  │                                                       │
  │ 7. Send: Ciphertext + Signature  ─────────────────>  │
  │                                                       │
  │                              8. Verify Signature     │
  │                                 (Alice's public key) │
  │                                                       │
  │                              9. Decrypt Message      │
  │                                 (Shared secret)      │
\`\`\`

**Security Properties:**

- **Forward Secrecy**: New key for each session
- **Authentication**: Digital signatures prove sender identity
- **Integrity**: AEAD (Authenticated Encryption with Associated Data)
- **Non-Repudiation**: Signatures cannot be forged

---

### 3. File Encryption Module

\`\`\`
┌─────────────────────────────────────────────────────────────┐
│              File Encryption Module                         │
├──────────────────┬───────────────────┬──────────────────────┤
│ Key Derivation   │    Encryption     │   Integrity Check    │
│                  │                   │                      │
│ • PBKDF2         │ • AES-256-GCM     │ • HMAC-SHA256        │
│ • 100k iterations│ • Unique nonce    │ • Hash verification  │
│ • Salt generation│ • FEK encryption  │ • Tamper detection   │
└──────────────────┴───────────────────┴──────────────────────┘
\`\`\`

**Encryption Flow:**

\`\`\`
1. File Input
   └─> SHA-256 Hash (original file)

2. Password + Salt
   └─> PBKDF2 (100,000 iterations)
       └─> Master Key (256 bits)

3. Generate FEK (File Encryption Key)
   └─> Random 256-bit key

4. Encrypt File
   └─> AES-256-GCM(file, FEK)
       └─> Ciphertext + Auth Tag

5. Encrypt FEK
   └─> AES-256-GCM(FEK, Master Key)
       └─> Encrypted FEK + Nonce

6. Generate HMAC
   └─> HMAC-SHA256(Ciphertext)
       └─> Integrity Tag

7. Store:
   - Encrypted File
   - Encrypted FEK
   - Salt
   - Nonce
   - HMAC Tag
   - Original Hash

8. SHA-256 Hash (encrypted file)
\`\`\`

**Key Hierarchy:**

\`\`\`
Password
   │
   ├─> PBKDF2 + Salt
   │      │
   │      └─> Master Key (256-bit)
   │             │
   │             └─> Encrypts FEK
   │                     │
   └─────────────────────┘
                          │
                          └─> FEK (File Encryption Key)
                                  │
                                  └─> Encrypts File Data
\`\`\`

---

### 4. Blockchain Audit Module

\`\`\`
┌─────────────────────────────────────────────────────────────┐
│              Blockchain Audit Module                        │
├──────────────────┬──────────────────┬──────────────────────┤
│  Block Structure │   Merkle Tree    │   Consensus          │
│                  │                  │                      │
│ • Index          │ • Tree building  │ • Proof-of-Work      │
│ • Timestamp      │ • Proof generation│ • Difficulty adjust │
│ • Data           │ • Verification   │ • Nonce calculation  │
│ • Hash           │                  │                      │
│ • Previous Hash  │                  │                      │
└──────────────────┴──────────────────┴──────────────────────┘
\`\`\`

**Block Structure:**

\`\`\`json
{
  "index": 123,
  "timestamp": 1703345678901,
  "data": {
    "event": "USER_LOGIN",
    "user": "alice@example.com",
    "details": {...}
  },
  "previousHash": "0000abc123...",
  "merkleRoot": "789def456...",
  "nonce": 45678,
  "hash": "0000bcd234..."
}
\`\`\`

**Merkle Tree Construction:**

\`\`\`
                    Root Hash
                   /          \
                 /              \
               /                  \
          H(0,1)                 H(2,3)
          /    \                 /    \
        /        \             /        \
      H(Tx0)   H(Tx1)       H(Tx2)   H(Tx3)
        │        │             │        │
      Tx0      Tx1           Tx2      Tx3
\`\`\`

**Verification Process:**

\`\`\`
1. Block Verification:
   - Validate hash format (leading zeros)
   - Verify previousHash matches previous block
   - Recalculate hash and compare
   - Verify Merkle root

2. Chain Verification:
   - Iterate through all blocks
   - Verify each link (previousHash)
   - Ensure no gaps or tampering

3. Merkle Proof Verification:
   - Given: Transaction + Merkle Path
   - Calculate: Hash up the tree
   - Verify: Root matches block's Merkle root
\`\`\`

**Consensus (Proof-of-Work):**

\`\`\`python
def mine_block(block, difficulty=4):
    target = '0' * difficulty
    nonce = 0
    
    while True:
        block.nonce = nonce
        block_hash = calculate_hash(block)
        
        if block_hash.startswith(target):
            block.hash = block_hash
            return block
        
        nonce += 1
\`\`\`

---

## Data Flow

### Complete User Journey

\`\`\`
1. REGISTRATION
   User Input (username, password)
        │
        ├─> Hash Password (Argon2id)
        ├─> Generate TOTP Secret
        ├─> Create QR Code
        │
        └─> Store: {
              user_id, 
              password_hash, 
              totp_secret,
              salt
            }
        │
        └─> Log to Blockchain: "USER_REGISTERED"

2. LOGIN
   User Input (username, password, TOTP code)
        │
        ├─> Verify Password (constant-time)
        ├─> Verify TOTP Code (30s window)
        │
        ├─> Generate Session Token (HMAC-SHA256)
        │
        └─> Log to Blockchain: "USER_LOGIN"
        │
        └─> Return: Session Token

3. SEND SECURE MESSAGE
   User Input (recipient, message)
        │
        ├─> Retrieve Recipient's Public Key
        ├─> Perform ECDH Key Exchange
        ├─> Derive Encryption Key (HKDF)
        │
        ├─> Encrypt Message (AES-256-GCM)
        ├─> Sign Ciphertext (ECDSA)
        │
        └─> Store: {
              message_id,
              sender,
              recipient,
              ciphertext,
              signature,
              timestamp
            }
        │
        └─> Log to Blockchain: "MESSAGE_SENT"

4. ENCRYPT FILE
   User Input (file, password)
        │
        ├─> Hash Original File (SHA-256)
        ├─> Derive Master Key (PBKDF2)
        ├─> Generate FEK
        │
        ├─> Encrypt File (AES-256-GCM + FEK)
        ├─> Encrypt FEK (Master Key)
        ├─> Generate HMAC (Integrity)
        │
        └─> Store: {
              file_id,
              encrypted_data,
              encrypted_fek,
              salt,
              nonce,
              hmac_tag,
              original_hash,
              timestamp
            }
        │
        └─> Log to Blockchain: "FILE_ENCRYPTED"

5. AUDIT TRAIL VERIFICATION
   User Request (verify blockchain)
        │
        ├─> Retrieve All Blocks
        │
        ├─> For Each Block:
        │     ├─> Verify Hash Format
        │     ├─> Verify Previous Link
        │     └─> Verify Merkle Root
        │
        └─> Return: Verification Report
\`\`\`

---

## Security Architecture

### Defense in Depth

\`\`\`
┌─────────────────────────────────────────────────────────────┐
│ Layer 1: Network Security                                   │
│ • TLS 1.3 encryption                                        │
│ • Certificate pinning                                       │
└─────────────────────────────────────────────────────────────┘
                           │
┌─────────────────────────────────────────────────────────────┐
│ Layer 2: Authentication & Authorization                     │
│ • Multi-factor authentication (MFA)                         │
│ • Session tokens (HMAC-SHA256)                              │
│ • Role-based access control                                 │
└─────────────────────────────────────────────────────────────┘
                           │
┌─────────────────────────────────────────────────────────────┐
│ Layer 3: Cryptographic Security                             │
│ • AES-256-GCM encryption                                    │
│ • ECDH key exchange                                         │
│ • ECDSA digital signatures                                  │
│ • Argon2id password hashing                                 │
└─────────────────────────────────────────────────────────────┘
                           │
┌─────────────────────────────────────────────────────────────┐
│ Layer 4: Data Security                                      │
│ • Encrypted storage                                         │
│ • Integrity verification (HMAC)                             │
│ • Blockchain audit logging                                  │
└─────────────────────────────────────────────────────────────┘
                           │
┌─────────────────────────────────────────────────────────────┐
│ Layer 5: Application Security                               │
│ • Input validation                                          │
│ • Rate limiting                                             │
│ • Secure memory management                                  │
│ • Exception handling                                        │
└─────────────────────────────────────────────────────────────┘
\`\`\`

### Cryptographic Key Management

\`\`\`
Key Hierarchy:

Root of Trust
    │
    ├─> Master Password
    │      │
    │      ├─> User Password (Argon2id hashed)
    │      └─> TOTP Secret (Base32 encoded)
    │
    ├─> Session Keys
    │      │
    │      └─> Session Token (HMAC-SHA256)
    │
    ├─> Message Keys
    │      │
    │      ├─> ECDH Private/Public Key Pair
    │      ├─> Shared Secret (ECDH)
    │      └─> Derived Key (HKDF)
    │
    └─> File Keys
           │
           ├─> Master Key (PBKDF2)
           └─> File Encryption Key (FEK)

Key Rotation:
- Session tokens: Every 24 hours
- Message keys: Per conversation
- File keys: Per file
- Password hash: On password change
\`\`\`

---

## Deployment Architecture

### Standalone Deployment

\`\`\`
┌─────────────────────────┐
│    User's Computer      │
│                         │
│  ┌──────────────────┐   │
│  │  CryptoVault App │   │
│  │                  │   │
│  │  ┌────────────┐  │   │
│  │  │ CLI/GUI    │  │   │
│  │  └────────────┘  │   │
│  │        │         │   │
│  │  ┌────────────┐  │   │
│  │  │  Modules   │  │   │
│  │  └────────────┘  │   │
│  │        │         │   │
│  │  ┌────────────┐  │   │
│  │  │Local Store │  │   │
│  │  └────────────┘  │   │
│  └──────────────────┘   │
└─────────────────────────┘
\`\`\`

### Client-Server Deployment

\`\`\`
┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│   Client 1   │      │   Client 2   │      │   Client 3   │
│              │      │              │      │              │
│  CryptoVault │      │  CryptoVault │      │  CryptoVault │
│     Client   │      │     Client   │      │     Client   │
└──────┬───────┘      └──────┬───────┘      └──────┬───────┘
       │                     │                     │
       │        HTTPS/TLS 1.3 (Encrypted)         │
       │                     │                     │
       └─────────────────────┴─────────────────────┘
                             │
                    ┌────────▼────────┐
                    │  Load Balancer  │
                    └────────┬────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
   ┌────▼─────┐        ┌────▼─────┐        ┌────▼─────┐
   │ Server 1 │        │ Server 2 │        │ Server 3 │
   │          │        │          │        │          │
   │CryptoVault│       │CryptoVault│       │CryptoVault│
   │  API     │        │  API     │        │  API     │
   └────┬─────┘        └────┬─────┘        └────┬─────┘
        │                   │                   │
        └───────────────────┴───────────────────┘
                            │
        ┌───────────────────┴───────────────────┐
        │                                       │
  ┌─────▼──────┐                    ┌──────────▼─────┐
  │  Database  │                    │   File Storage │
  │  Cluster   │                    │    (S3/Cloud)  │
  └────────────┘                    └────────────────┘
         │                                   │
  ┌──────▼───────┐              ┌───────────▼────────┐
  │  Blockchain  │              │  Encrypted Files   │
  │    Ledger    │              │  (AES-256-GCM)     │
  └──────────────┘              └────────────────────┘
\`\`\`

### Microservices Architecture (Scalable)

\`\`\`
                    ┌─────────────────────┐
                    │    API Gateway      │
                    │  (Authentication)   │
                    └─────────┬───────────┘
                              │
         ┌────────────────────┼────────────────────┐
         │                    │                    │
   ┌─────▼──────┐      ┌─────▼──────┐      ┌─────▼──────┐
   │   Auth     │      │ Messaging  │      │Encryption  │
   │  Service   │      │  Service   │      │  Service   │
   └─────┬──────┘      └─────┬──────┘      └─────┬──────┘
         │                   │                    │
         │                   │                    │
   ┌─────▼──────┐      ┌─────▼──────┐      ┌─────▼──────┐
   │  Auth DB   │      │  Msg Queue │      │ File Store │
   └────────────┘      └────────────┘      └────────────┘
                              │
                       ┌──────▼──────┐
                       │ Blockchain  │
                       │   Service   │
                       └──────┬──────┘
                              │
                       ┌──────▼──────┐
                       │ Blockchain  │
                       │   Ledger    │
                       └─────────────┘
\`\`\`

---

## Technology Stack

### Core Technologies

- **Language**: Python 3.9+
- **Cryptography**: `cryptography` library (Python Cryptographic Authority)
- **Database**: SQLite / PostgreSQL
- **Storage**: Local filesystem / S3-compatible storage

### Key Libraries

\`\`\`
cryptography==41.0.7      # Core crypto operations
argon2-cffi==23.1.0       # Argon2id password hashing
pyotp==2.9.0              # TOTP implementation
qrcode==7.4.2             # QR code generation
pytest==7.4.3             # Testing framework
\`\`\`

### Development Tools

- **Version Control**: Git
- **CI/CD**: GitHub Actions
- **Code Quality**: pylint, black, mypy
- **Security Scanning**: bandit, safety

---

## Performance Considerations

### Optimization Strategies

1. **Lazy Loading**: Load modules only when needed
2. **Caching**: Cache derived keys for session duration
3. **Parallel Processing**: Encrypt/decrypt multiple files concurrently
4. **Memory Management**: Wipe sensitive data after use

### Scalability

- **Horizontal Scaling**: Add more server instances
- **Vertical Scaling**: Increase CPU/RAM for crypto operations
- **Database Sharding**: Partition blockchain by time period
- **CDN**: Distribute static assets

---

## Conclusion

CryptoVault's architecture is designed with security, modularity, and scalability as core principles. Each layer provides specific functionality while maintaining clear separation of concerns, making the system maintainable and extensible.

For more details on specific modules, see:
- [Security Analysis](security_analysis.md)
- [User Guide](user_guide.md)

---

**Document Version**: 1.0  
**Last Updated**: December 2025  
**Authors**: CryptoVault Team
