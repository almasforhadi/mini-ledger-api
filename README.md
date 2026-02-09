
# Mini Ledger API

A lightweight Django REST API for managing customers and their ledger entries (credits/debits). This repository implements user authentication, customer CRUD, ledger entries per customer, and a summary endpoint that returns total credit, total debit, and balance for each customer.

## Features

- User registration and login (per-user data isolation)
- Customer management: create, list, update, delete
- Ledger entries: add entries, list by customer, filter by date range and type (credit/debit)
- Customer summary endpoint: `total_credit`, `total_debit`, `balance` (credit − debit)
- Postman collection included for quick API testing
- Optional Docker support (Dockerfile and docker-compose provided)

## Tech Stack

- Python 3.10+
- Django
- Django REST Framework
- SQLite (default) — swapable to PostgreSQL if desired

## Quick Setup (Local)

1. Create and activate a virtual environment:

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Apply migrations and create a superuser (optional):

```bash
python manage.py migrate
python manage.py createsuperuser
```

4. Run the development server:

```bash
python manage.py runserver
```

5. Import the Postman collection `postman_collection.json` to explore the API endpoints and example requests.

## Docker (Optional)

This project includes a `Dockerfile` and `docker-compose.yml` for containerized development.

Build and run with Docker Compose:

```bash
docker-compose up --build
```

This will build the image and run the web service. Adjust settings or environment variables in `mini_ledger/docker-compose.yml` as needed.

## Running Tests

Run the Django test suite with:

```bash
python manage.py test
```

## API Notes

The exact routes are available in the included Postman collection. Typical endpoints implemented by the project include (confirm in Postman collection for exact paths):

- Authentication: register / login endpoints
- Customers: create, list, retrieve, update, delete
- Ledger entries: add entry, list entries for a customer, filter by `entry_date` and `type` (credit/debit)
- Customer summary: returns `total_credit`, `total_debit`, and `balance`

Only authenticated users can access their own data.

## Postman

Import `postman_collection.json` at the repository root to quickly exercise the API. The collection contains example requests for authentication, customers, ledger entries, filters, and the summary endpoint.

## Contributing

Small, focused pull requests are welcome. Please include tests for new features or bug fixes.

## License

This project is provided for assessment purposes. Adjust licensing as needed for production use.
