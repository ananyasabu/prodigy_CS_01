# Caesar Cipher Implementation

A classic encryption technique implemented in Python that shifts letters by a fixed number of positions in the alphabet. This implementation provides a simple yet educational demonstration of substitution cipher principles.

## 📚 Overview

The Caesar Cipher is one of the simplest and most widely known encryption techniques. It works by shifting each letter in the plaintext by a fixed number of positions down the alphabet. For example, with a shift of 3, 'A' becomes 'D', 'B' becomes 'E', and so on.

## ✨ Features

- **Encrypt messages** with any integer shift (positive or negative)
- **Decrypt messages** using the original shift value
- **Brute force decryption** - try all 25 possible shifts (educational)
- **Preserves case** - uppercase and lowercase letters are handled separately
- **Maintains non-alphabetic characters** - spaces, punctuation, and numbers remain unchanged
- **Interactive CLI** - user-friendly menu-driven interface
- **Demo mode** - pre-configured examples to demonstrate functionality

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher
- No additional libraries required (uses only standard library)

### Installation

1. Clone or download the `caesar_cipher.py` file to your local machine

2. Run the program:
```bash
python caesar_cipher.py
