# Service for Theater

This is a Django-based API for managing theater performances, reservations, and tickets.

## Installation and Local Setup

### Prerequisites
- Python 3.11
- Docker and Docker Compose
- PostgreSQL (if not using Docker)

### Installation via GitHub

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/service_for_theater.git
   cd service_for_theater
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   Create a `.env` file in the root directory with the following content:
   ```
   SECRET_KEY=your_secret_key
   POSTGRES_DB=your_database_name
   POSTGRES_USER=your_database_user
   POSTGRES_PASSWORD=your_database_password
   POSTGRES_HOST=localhost
   POSTGRES_PORT=5432
   ```

4. Apply migrations and run the server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

5. Access the API at http://127.0.0.1:8000

### Run with Docker

1. Build and start the containers:
   ```bash
   docker-compose up --build
   ```

2. Access the API at http://127.0.0.1:8000