# 🐙 Kraken Password Cracker

**Kraken** is a powerful, user-friendly password cracking tool with both GUI and CLI interfaces. It supports hash cracking and web login brute-forcing capabilities.

![Python](https://img.shields.io/badge/python-3.12+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ⚡ Features

### Hash Cracking
- **Multiple Hash Algorithms**: MD5, SHA-256, SHA-512
- **Dictionary Attacks**: Uses wordlists to crack password hashes
- **Real-time Progress**: Live output showing cracking progress
- **Fast Processing**: Optimized for speed

### Web Cracking
- **HTTP Login Brute Force**: Test web login forms
- **Customizable Form Fields**: Support for different login form structures
- **Username & Password Lists**: Use custom wordlists for both fields
- **Success Detection**: Identifies successful login attempts

### User Interface
- **GUI Application**: Intuitive graphical interface with tabbed layout
- **CLI Application**: Command-line interface for terminal users
- **Live Output Logs**: Real-time feedback on cracking progress
- **File Browser**: Easy wordlist selection

## 🚀 Installation

### Prerequisites
- Python 3.12 or higher
- pip (Python package installer)

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/Keshav-gehlot/Kraken-password-cracker.git
cd Kraken-password-cracker
```

2. **Create a virtual environment**
```bash
python -m venv .venv
```

3. **Activate the virtual environment**

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/Mac:**
```bash
source .venv/bin/activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
```

## 📖 Usage

### GUI Mode (Recommended)

Launch the graphical interface:
```bash
python kraken_gui.py
```

The GUI provides:
- **Hash Cracker Tab**: Enter hash, select algorithm, choose wordlist
- **Web Cracker Tab**: Configure target URL, usernames, passwords
- **Real-time Output**: View progress and results instantly

### CLI Mode

For command-line usage:
```bash
python kraken.py
```

Follow the interactive menu to:
1. Crack hashed passwords
2. Brute-force HTTP login
3. Exit

## 🎯 Examples

### Hash Cracking Example

**Using GUI:**
1. Open Kraken GUI
2. Go to "Hash Cracker" tab
3. Enter hash: `5f4dcc3b5aa765d61d8327deb882cf99`
4. Select algorithm: `md5`
5. Choose wordlist: `wordlists/common.txt`
6. Click "Start Crack"

**Using CLI:**
```bash
python kraken.py
# Select option 1
# Enter hash: 5f4dcc3b5aa765d61d8327deb882cf99
# Algorithm: md5
# Uses default wordlist: wordlists/common.txt
```

### Web Cracking Example

**Using GUI:**
1. Open Kraken GUI
2. Go to "Web Cracker" tab
3. Enter target URL: `http://example.com/login`
4. Select username and password wordlists
5. Configure success detection string
6. Click "Start Attack"

## 📁 Project Structure

```
Kraken-password-cracker/
│
├── kraken_gui.py          # GUI application
├── kraken.py              # CLI application
├── modules/
│   ├── __init__.py
│   ├── hash_cracker.py    # Hash cracking logic
│   └── web_cracker.py     # Web brute-force logic
├── wordlists/
│   └── common.txt         # Sample wordlist
├── requirements.txt       # Python dependencies
├── .gitignore
└── README.md
```

## 🔧 Configuration

### Wordlists

Place your custom wordlists in the `wordlists/` directory. Common formats:
- One password per line
- UTF-8 encoding
- Plain text files (.txt)

### Supported Hash Types

- **MD5**: 32-character hexadecimal
- **SHA-256**: 64-character hexadecimal
- **SHA-512**: 128-character hexadecimal

## ⚠️ Legal Disclaimer

**IMPORTANT**: This tool is for **educational purposes** and **authorized security testing only**.

- Only use on systems you own or have explicit permission to test
- Unauthorized access to computer systems is illegal
- The authors are not responsible for misuse or illegal activities
- Always comply with local laws and regulations
- Obtain written permission before testing any system

## 🛡️ Ethical Usage

Kraken is designed for:
- Learning cybersecurity concepts
- Authorized penetration testing
- Security research
- Password strength testing (your own passwords)
- Educational demonstrations

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 Future Improvements

- [ ] Add more hash algorithms (bcrypt, Argon2, NTLM)
- [ ] Implement multi-threading for faster cracking
- [ ] Progress bars with ETA calculations
- [ ] Rule-based attacks (append numbers, capitalize, etc.)
- [ ] GPU acceleration support
- [ ] Session save/restore
- [ ] Export results to JSON/CSV
- [ ] Dark/Light theme toggle
- [ ] Rainbow table support

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Keshav Gehlot**
- GitHub: [@Keshav-gehlot](https://github.com/Keshav-gehlot)

## 🙏 Acknowledgments

- Thanks to the Python community
- Inspired by professional penetration testing tools
- Built for educational purposes

---

**Remember**: With great power comes great responsibility. Use Kraken ethically and legally! 🐙
