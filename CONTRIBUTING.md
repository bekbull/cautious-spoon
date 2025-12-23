# Contributing to CryptoVault

Thank you for your interest in contributing to CryptoVault! This document provides guidelines for contributing to the project.

## Team Members

- **Bekarys** ([@Bekarys10](https://github.com/Bekarys10)) - Authentication & Security Lead
- **Aslan** ([@Asik062](https://github.com/Asik062)) - Cryptography & Messaging Lead
- **Bekbol** ([@bekbull](https://github.com/bekbull)) - Blockchain & Integration Lead

## Development Setup

1. Fork the repository
2. Clone your fork:
   \`\`\`bash
   git clone https://github.com/YOUR_USERNAME/cryptovault.git
   cd cryptovault
   \`\`\`

3. Create a virtual environment:
   \`\`\`bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\\Scripts\\activate
   \`\`\`

4. Install dependencies:
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

5. Create a feature branch:
   \`\`\`bash
   git checkout -b feature/your-feature-name
   \`\`\`

## Code Standards

### Python Style Guide

We follow PEP 8 with these tools:
- **black** for code formatting
- **pylint** for linting
- **mypy** for type checking

Run before committing:
\`\`\`bash
black cryptovault/
pylint cryptovault/
mypy cryptovault/
\`\`\`

### Security Guidelines

1. **No hardcoded secrets**: Use environment variables
2. **Input validation**: Validate all user inputs
3. **Constant-time operations**: For cryptographic comparisons
4. **Memory security**: Wipe sensitive data after use
5. **Error handling**: Don't leak sensitive information in errors

### Testing Requirements

All new features must include:
- Unit tests (coverage > 80%)
- Integration tests where applicable
- Security tests for cryptographic functions

Run tests:
\`\`\`bash
pytest tests/ -v --cov=cryptovault
\`\`\`

## Commit Message Format

Use conventional commit format:

\`\`\`
<type>(<scope>): <subject>

<body>

<footer>
\`\`\`

**Types:**
- \`feat\`: New feature
- \`fix\`: Bug fix
- \`docs\`: Documentation changes
- \`style\`: Code style changes (formatting)
- \`refactor\`: Code refactoring
- \`test\`: Adding tests
- \`chore\`: Maintenance tasks

**Example:**
\`\`\`
feat(auth): add Argon2id password hashing

- Implement Argon2id with configurable parameters
- Add unit tests for password verification
- Update documentation

Closes #123
\`\`\`

## Pull Request Process

1. Update documentation if needed
2. Add tests for new features
3. Ensure all tests pass
4. Run security scans:
   \`\`\`bash
   bandit -r cryptovault/
   safety check
   \`\`\`

5. Create pull request with:
   - Clear description of changes
   - Link to related issues
   - Screenshots (if UI changes)

6. Request review from team leads:
   - @Bekarys10 for authentication changes
   - @Asik062 for cryptography changes
   - @bekbull for blockchain changes

## Module-Specific Guidelines

### Authentication Module
- Use Argon2id for password hashing (not bcrypt or SHA)
- Implement constant-time comparisons
- Add rate limiting for authentication attempts
- Log all authentication events to blockchain

### Messaging Module
- Use ECDH (Curve25519) for key exchange
- Use AES-256-GCM for encryption (not CBC mode)
- Sign all messages with ECDSA
- Generate unique nonce per message

### Encryption Module
- Use PBKDF2 with 100,000+ iterations
- Generate unique salt per file
- Verify HMAC before decryption
- Store original file hash

### Blockchain Module
- Validate all blocks before adding to chain
- Generate Merkle proofs for transactions
- Implement proper difficulty adjustment
- Regular integrity checks

## Security Vulnerability Reporting

**DO NOT** open public issues for security vulnerabilities.

Instead, email: security@cryptovault.dev

Include:
- Description of vulnerability
- Steps to reproduce
- Impact assessment
- Suggested fix (if any)

We will respond within 48 hours.

## Code Review Checklist

Before requesting review, ensure:

- [ ] Code follows style guidelines
- [ ] All tests pass
- [ ] Documentation updated
- [ ] No security vulnerabilities
- [ ] No hardcoded secrets
- [ ] Performance acceptable
- [ ] Error handling implemented
- [ ] Logging added where appropriate

## Questions?

- **Documentation**: Check [docs/](docs/)
- **Issues**: Browse [GitHub Issues](https://github.com/YOUR_ORG/cryptovault/issues)
- **Email**: team@cryptovault.dev

Thank you for contributing to CryptoVault! 🔐
