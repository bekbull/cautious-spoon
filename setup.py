#!/usr/bin/env python3
"""
CryptoVault - Enterprise Cryptographic Security Suite

A comprehensive cryptographic security platform implementing modern encryption 
standards, secure authentication, and blockchain-based audit logging.
"""

from setuptools import setup, find_packages
import pathlib

# Read README for long description
HERE = pathlib.Path(__file__).parent
README = (HERE / "README.md").read_text(encoding='utf-8')

# Read requirements
REQUIREMENTS = (HERE / "requirements.txt").read_text(encoding='utf-8').splitlines()

setup(
    name="cryptovault",
    version="1.0.0",
    description="Enterprise Cryptographic Security Suite",
    long_description=README,
    long_description_content_type="text/markdown",
    
    # Author information
    author="CryptoVault Team",
    author_email="team@cryptovault.dev",
    
    # URLs
    url="https://github.com/YOUR_ORG/cryptovault",
    project_urls={
        "Bug Reports": "https://github.com/YOUR_ORG/cryptovault/issues",
        "Source": "https://github.com/YOUR_ORG/cryptovault",
        "Documentation": "https://docs.cryptovault.dev",
    },
    
    # License
    license="MIT",
    
    # Classifiers
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Information Technology",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Natural Language :: English",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Security",
        "Topic :: Security :: Cryptography",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Typing :: Typed",
    ],
    
    # Keywords
    keywords=[
        "cryptography",
        "encryption",
        "authentication",
        "security",
        "blockchain",
        "mfa",
        "2fa",
        "totp",
        "aes",
        "ecdh",
        "ecdsa",
        "argon2",
    ],
    
    # Package configuration
    packages=find_packages(exclude=["tests", "tests.*", "examples", "docs"]),
    python_requires=">=3.9",
    
    # Dependencies
    install_requires=[
        "cryptography>=41.0.7",
        "argon2-cffi>=23.1.0",
        "pyotp>=2.9.0",
        "qrcode[pil]>=7.4.2",
        "pillow>=10.1.0",
    ],
    
    # Optional dependencies
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "pytest-cov>=4.1.0",
            "pytest-mock>=3.12.0",
            "pylint>=3.0.3",
            "black>=23.12.1",
            "mypy>=1.7.1",
            "flake8>=6.1.0",
            "bandit>=1.7.5",
            "safety>=2.3.5",
        ],
        "web": [
            "flask>=3.0.0",
            "sqlalchemy>=2.0.23",
        ],
        "docs": [
            "sphinx>=7.2.6",
            "sphinx-rtd-theme>=2.0.0",
        ],
    },
    
    # Entry points (CLI commands)
    entry_points={
        "console_scripts": [
            "cryptovault=cryptovault.cli:main",
        ],
    },
    
    # Package data
    include_package_data=True,
    package_data={
        "cryptovault": [
            "py.typed",  # Marker file for type hints
        ],
    },
    
    # Platform
    platforms="any",
    
    # Zip safe
    zip_safe=False,
)
