# GyaanShelf

**GyaanShelf** is a Flask-based book reselling platform that connects buyers and sellers in a single marketplace. Users can list books, browse by category or keyword, manage a wishlist, communicate through in-app messages, complete purchases, and leave reviews.

[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0%2B-4479A1?logo=mysql&logoColor=white)](https://www.mysql.com/)
[![License](https://img.shields.io/badge/license-Unspecified-lightgrey)](#license)

## Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Database Setup](#database-setup)
- [Running the Application](#running-the-application)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [Environment Variables](#environment-variables)
- [Security Notes](#security-notes)
- [Troubleshooting](#troubleshooting)
- [License](#license)

## Features

### Marketplace

- Register and authenticate users with validated email, phone, and password fields
- Create, edit, and remove book listings
- Upload and optimize book cover images
- Automatically generate cover images for listings without an uploaded image
- Browse listings with pagination, keyword search, and category filters
- View detailed book pages, view counts, seller information, and similar books

### Transactions and Community

- Add books to a personal wishlist
- Initiate and manage direct exchanges, shipping, or local-pickup transactions
- Track purchase and sales activity through the dashboard
- Approve, complete, and cancel transactions
- Exchange messages about specific books
- Submit ratings and reviews after a completed purchase
- Use a dedicated admin view for platform moderation

## Technology Stack

| Component | Technology |
| --- | --- |
| Backend | Python, Flask |
| Database | MySQL with PyMySQL |
| Authentication | Flask sessions, Werkzeug password hashing |
| Image Handling | Pillow |
| Frontend | Jinja templates, HTML, CSS, and JavaScript |
| Configuration | Environment variables and `python-dotenv` |

## Prerequisites

- Python 3.8 or newer
- MySQL 8.0 or a compatible MySQL server
- `pip` and `venv`
- Git

## Installation

### Linux and macOS

```bash
git clone https://github.com/Astha2159/GyaanShelf.git
cd GyaanShelf
chmod +x setup.sh
./setup.sh
```

### Windows

```bat
git clone https://github.com/Astha2159/GyaanShelf.git
cd GyaanShelf
setup.bat
```

The setup scripts create a virtual environment and install dependencies from `requirements.txt`. You can also configure the environment manually:

```bash
python -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

On Windows, activate the environment with:

```bat
venv\Scripts\activate
```

## Configuration

The application reads database and runtime settings from environment variables and provides local-development defaults.

Create a `.env` file in the project root if you want to keep local configuration outside the source code:

```dotenv
SECRET_KEY=replace-with-a-long-random-secret
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=your_mysql_password
MYSQL_DB=gyaanshelf
UPLOAD_FOLDER=static/uploads
MAX_CONTENT_LENGTH=16777216
PORT=5000
FLASK_DEBUG=true
```

> **Production:** Always set `SECRET_KEY` to a strong random value and disable Flask debug mode.

## Database Setup

1. Start MySQL and sign in:

   ```bash
   mysql -u root -p
   ```

2. Import the schema:

   ```sql
   source /absolute/path/to/GyaanShelf/database.sql
   ```

   Alternatively, from the project root:

   ```bash
   mysql -u root -p < database.sql
   ```

The schema creates the `gyaanshelf` database and the `users`, `books`, `transactions`, `wishlist`, `reviews`, and `messages` tables.

If an older `books` table is missing the `condition` column, `fix_db.py` can apply that migration. Update the database credentials in `fix_db.py` before running it:

```bash
python fix_db.py
```

## Running the Application

With MySQL running and configured, start the Flask server:

```bash
python app.py
```

Open <http://localhost:5000> in a browser.

The server listens on `0.0.0.0` and uses port `5000` by default. The `PORT` and `FLASK_DEBUG` environment variables control the port and debug behavior.

## Project Structure

```text
GyaanShelf/
├── app.py               # Flask application, routes, models, and authentication
├── database.sql         # MySQL database and table definitions
├── fix_db.py            # Small migration helper for the legacy condition column
├── image_generator.py   # Automatic book-cover image generation
├── requirements.txt     # Python dependencies
├── setup.sh             # Linux/macOS environment setup script
├── setup.bat            # Windows environment setup script
└── .gitignore           # Repository ignore rules
```

Runtime assets are stored by default in `static/uploads`. Flask Jinja templates are loaded from the configured `templates` directory and may be organized by page as the application grows.

## Usage

1. Create an account and sign in.
2. Add a book with a title, author, category, price, condition, and optional cover image.
3. Browse or search the marketplace for available books.
4. Open a listing to view details or contact the seller.
5. Add an item to your wishlist for later.
6. Start a transaction and follow it through approval and completion.
7. Add a review after an eligible purchase.

## Environment Variables

| Variable | Default | Purpose |
| --- | --- | --- |
| `SECRET_KEY` | `your-secret-key-change-in-production` | Session signing and Flask secret |
| `MYSQL_HOST` | `localhost` | MySQL server host |
| `MYSQL_USER` | `root` | MySQL username |
| `MYSQL_PASSWORD` | `astha123` | MySQL password |
| `MYSQL_DB` | `gyaanshelf` | Database name |
| `UPLOAD_FOLDER` | `static/uploads` | Directory for uploaded and generated images |
| `MAX_CONTENT_LENGTH` | `16777216` | Maximum upload size in bytes (16 MB) |
| `PORT` | `5000` | Application port |
| `FLASK_DEBUG` | `true` | Enables Flask debug mode when set to `true` |

## Security Notes

- Replace development credentials and the default Flask secret before deployment.
- The default configuration is intended for local development, not production.
- Use HTTPS, a production WSGI server, and restricted database privileges in deployed environments.
- Uploaded filenames are normalized and restricted to supported image extensions.
- Run migrations and application startup against a database account that has only the permissions GyaanShelf requires.

## Troubleshooting

### Database connection fails

Confirm that MySQL is running and that `MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, and `MYSQL_DB` match your local database configuration.

### Tables are missing

Import `database.sql` again, or ensure the database user has permission to create tables and indexes.

### Flask cannot find templates or static assets

Verify that the repository contains the expected `templates/` and `static/` directories and that template filenames match the names used in `app.py`.

### Virtual environment does not activate

Create a fresh environment and activate it using the command for your operating system:

```bash
python -m venv venv
```

## License

No license has been declared for this repository. Copyright terms should be clarified before reuse or redistribution.
