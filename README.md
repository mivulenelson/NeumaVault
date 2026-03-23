NeumaVault: Zero-Knowledge Secure File Storage

NeumaVault is a professional-grade, encrypted file storage solution designed with a Zero-Knowledge Architecture. 

By utilizing client-side encryption, the server (storage backend) never sees the raw content of your files—only encrypted blobs that are mathematically impossible to decrypt without the client's master key.

System Architecture
The project is split into two distinct environments to ensure maximum security:

Client-Side (Frontend): A PySide6 GUI application that handles all cryptographic operations locally. It derives a 256-bit key from a user password using PBKDF2.

Server-Side (Backend): A containerized FastAPI service running in Docker. It manages file storage and metadata but remains "blind" to the file contents.

Task Queue: Celery and RabbitMQ are integrated for background processing and monitoring of vault activities.

Security Features
Authenticated Encryption: Uses AES-256-CCM (Counter with CBC-MAC). This provides both Confidentiality (hiding data) and Integrity (detecting if a file was tampered with on the server).

Key Derivation: Implements PBKDF2HMAC with SHA-256 and 100,000 iterations to protect against brute-force attacks.

Stateless Backend: The server stores encrypted .enc files and does not require a database for file content, reducing the attack surface.

Infrastructure Isolation: All backend components (API, Redis, RabbitMQ) are isolated within a private Docker network.

Tech Stack
1. Component	Technology
2. GUI Framework	PySide6 (Qt for Python)
3. Backend API	FastAPI / Uvicorn
4. Cryptography	cryptography (Hazmat layer)
5. Containerization	Docker / Docker Compose
6. Message Broker	RabbitMQ
7. Task Queue	Celery & Redis

Getting Started
1. Prerequisites
Python 3.11+

Docker & Docker Compose

Pip dependencies: requests, PySide6, cryptography

2. Launch the Backend (Docker)
From the project root, start the storage infrastructure:

Bash
docker-compose up --build -d
This will start the Security API, RabbitMQ, and the Celery worker.

3. Launch the Client
In a separate terminal on your host machine:


Forensics & Integrity
The system includes a built-in Integrity Check. If an encrypted file is modified by even a single bit while stored on the server, the CryptoEngine will detect the MAC tag mismatch during download and trigger a Security Alert, refusing to decrypt the corrupted data.
