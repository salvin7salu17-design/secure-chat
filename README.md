# Secure Chat

A Django-based secure messaging platform implementing end-to-end encryption for team communication using Diffie-Hellman key exchange and AES encryption.

## Features

### Core Functionality
- **End-to-End Encryption**: All messages are encrypted using AES encryption with keys derived from Diffie-Hellman key exchange
- **Team Management**: Create and manage teams with multiple members
- **Secure Messaging**: Real-time encrypted chat between team members and teams
- **File Sharing**: Secure document sharing within teams
- **Video Conferencing**: Schedule and manage video conferences

### Security Features
- **Diffie-Hellman Key Exchange**: Secure key generation and exchange between parties
- **AES-256 Encryption**: Industry-standard encryption for all messages
- **Private Key Management**: Users maintain their own private keys for decryption
- **Session-based Authentication**: Secure user sessions with Django's built-in authentication

### User Roles
- **Admin**: Manage all teams and members, system oversight
- **Team Leader**: Manage team members, schedule conferences, send files
- **Team Member**: Participate in encrypted chats, receive files, join conferences

## Technology Stack

- **Backend**: Django 3.x
- **Database**: SQLite3
- **Encryption**: PyCryptodome (AES, Diffie-Hellman)
- **Frontend**: HTML5, CSS3, JavaScript
- **Session Management**: Django Sessions

## Project Structure

```
Secure_chat/
├── teams/                      # Main Django application
│   ├── models.py              # Database models
│   ├── views.py               # Business logic and views
│   ├── urls.py                # URL routing
│   └── migrations/            # Database migrations
├── templates/                 # HTML templates
│   ├── index.html
│   ├── login.html
│   ├── member_chat.html
│   ├── team_chat.html
│   └── ...
├── static/                    # Static assets (CSS, JS, images)
├── defie-helmaann/           # Encryption utilities
│   └── deffie_helmann_AES_enc_dec.py
├── media/                     # Uploaded files storage
├── manage.py                  # Django management script
└── db.sqlite3                 # SQLite database
```

## Database Models

### Team Registration (`team_reg`)
- Department name
- Number of members
- Email and phone
- Password

### Member Registration (`member_reg`)
- Name and department ID
- Email and phone
- Password and address

### Encrypted Chats (`chats`)
- Member and team IDs
- Encrypted messages (BinaryField)
- Initialization Vector (IV) for AES

### Public Key Table (`public_key_table`)
- Member and team IDs
- Prime and base values (Diffie-Hellman)
- Public keys for both parties

### File Management (`files_tbl`)
- Document names and file storage
- Member and team associations

### Video Conferences (`video_conference`)
- Subject, date, and meeting link
- Team associations

## Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/salvin7salu17-design/secure-chat.git
   cd secure-chat
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install django pycryptodome
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   Open your browser and navigate to `http://127.0.0.1:8000`

## Default Admin Credentials

- **Email**: admin@gmail.com
- **Password**: admin

## Usage Guide

### For Team Leaders

1. **Register a Team**: Create a new team account
2. **Add Members**: Add team members with their details
3. **Generate Keys**: Generate encryption keys for secure communication
4. **Start Chat**: Initiate encrypted conversations with members
5. **Schedule Conferences**: Set up video conferences for the team
6. **Share Files**: Upload and share documents securely

### For Team Members

1. **Login**: Use credentials provided by team leader
2. **Generate Keys**: Generate your encryption keys
3. **Enter Private Key**: Input your private key to access chats
4. **View Chats**: Access encrypted messages from your team
5. **Download Files**: Access shared documents
6. **Join Conferences**: Participate in scheduled video meetings

### Encryption Flow

1. **Key Generation**: Both parties generate private/public key pairs using Diffie-Hellman
2. **Key Exchange**: Public keys are exchanged through the server
3. **Shared Secret**: Each party calculates the shared secret using their private key and the other's public key
4. **Message Encryption**: Messages are encrypted using AES with the shared secret
5. **Message Decryption**: Recipients decrypt messages using the shared secret

## Security Considerations

- **Private Keys**: Users must securely store their private keys
- **Session Security**: Sessions expire after inactivity
- **No Plain Text**: Messages are never stored in plain text
- **Secure File Storage**: Uploaded files are stored with access controls

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `/` | Home page |
| `/login/` | User login |
| `/register/` | Team registration |
| `/addlogin/` | Login processing |
| `/addregister/` | Registration processing |
| `/member/` | Member registration page |
| `/addmember/` | Add member processing |
| `/viewmembers/` | View team members |
| `/member_chat/` | Member chat interface |
| `/chat_team/` | Team chat interface |
| `/generate_public_key/` | Generate encryption keys |
| `/conference/` | Schedule conference |
| `/sent_file/<id>/` | Send file to member |
| `/viewdocs/` | View documents |
| `/logout/` | User logout |

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Django Framework
- PyCryptodome Library
- Diffie-Hellman Key Exchange Algorithm
- AES Encryption Standard

## Contact

For questions or support, please contact the project maintainer.

---

**Note**: This is a demonstration project for educational purposes. For production use, additional security measures and optimizations are recommended.
