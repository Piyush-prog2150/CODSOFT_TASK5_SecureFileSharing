# Secure File Sharing System

## Overview

This project was developed as part of the **CodSoft Cyber Security Internship (Task 5)**.

The application allows authenticated users to upload files securely. Before storing the files on the server, they are encrypted using the **Fernet encryption algorithm** provided by the Python `cryptography` library.

Users can also download the encrypted files from the server.

---

## Features

- User Login Authentication
- Secure File Upload
- File Encryption Before Storage
- Download Encrypted Files
- Simple Web Interface

---

## Technologies Used

- Python
- Flask
- Cryptography (Fernet)
- HTML
- CSS

---

## Project Structure

```
CODSOFT_TASK5_SecureFileSharing
│
├── app.py
├── requirements.txt
├── README.md
├── uploads/
├── templates/
│   ├── login.html
│   └── dashboard.html
└── screenshots/
```

---

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## Login Credentials

**Username:** admin

**Password:** admin123

---

## Internship

**CodSoft Cyber Security Internship**

**Task 5 – Secure File Sharing System**