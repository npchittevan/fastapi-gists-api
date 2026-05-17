# GitHub Gists API

Simple FastAPI application that retrieves public GitHub gists for a given username.

---

## Features

- Fetch public GitHub gists
- Clean project structure
- Error handling
- Automated tests with pytest
- Dockerized application
- Runs on port 8080

---

## Requirements

- Python 3.12+
- Docker (optional)

---

## Run Locally

### 1. Clone Repository

```bash
git clone <repository-url>
cd github-gists-api
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

#### Linux / Mac

```bash
source venv/bin/activate
```

#### Windows

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Start Application

```bash
uvicorn app.main:app --reload --port 8080
```

---

## API Endpoint

### Get User Gists

```http
GET /gists/{username}
```

### Example

```bash
curl http://localhost:8080/gists/octocat
```

---

## Run Tests

```bash
pytest
```

---

## Build Docker Image

```bash
docker build -t github-gists-api .
```

---

## Run Docker Container

```bash
docker run -p 8080:8080 github-gists-api
```

---

## Example Response

```json
{
  "username": "octocat",
  "count": 1,
  "gists": [
    {
      "id": "123",
      "description": "Sample gist",
      "url": "https://gist.github.com/sample"
    }
  ]
}
```