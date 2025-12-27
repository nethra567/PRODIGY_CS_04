# Ethical Keylogger (Python | Keyboard Module)

### Overview
This project is an **educational keystroke logger** built using Python's `keyboard` module.  
It records keys pressed on the system and stores them in a log file with timestamps.  
This project is developed exclusively for **learning, research, and cybersecurity training purposes**.

>  **Important:** Unauthorized use of keyloggers is illegal.  
> This tool must only be used on your own system or with explicit written consent.

---

## Project Goals
- Learn how event-based key capture works
- Understand how system-wide keylogging functions
- Practice Python file handling & logging
- Build awareness for detecting similar malicious programs

---

## Technologies Used
| Component | Description |
|----------|--------------|
| Python 3 | Main programming language |
| `keyboard` module | Captures keystrokes |
| File Handling | Saves logs with timestamps |

---

##  Installation

### 1️. Install Python
Check Python version:
```bash
python --version
```
2️. Install Required Library
```bash
pip install keyboard
```
Running the Program
```bash
python keylogger.py
```

Project Structure
```bash
keyboard_keylogger/
│
├── keylogger.py         # Main keylogging script
├── keystrokes.log       # Generated log file
└── README.md             # Documentation (this file)

```
Example Log Output
```bash
[2025-12-27 14:12:52] n
[2025-12-27 14:12:56] e
[2025-12-27 14:12:57] t
[2025-12-27 14:12:57] h
[2025-12-27 14:12:58] r
[2025-12-27 14:12:58] a
[2025-12-27 14:13:11] space
[2025-12-27 14:13:15] t
[2025-12-27 14:13:16] a
[2025-12-27 14:13:16] s
[2025-12-27 14:13:17] k
[2025-12-27 14:13:19] 4
[2025-12-27 14:13:22] space
```

