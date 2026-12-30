# FastAPI Routes and Pydantic Models

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Framework-009688)
![Pydantic](https://img.shields.io/badge/Pydantic-Validation-E92063)
![Tests](https://img.shields.io/badge/Tests-7%20Passed-success)

## 1. Project Overview

This project demonstrates the fundamentals of building REST APIs using FastAPI and validating request data using Pydantic models.

The project implements GET and POST endpoints, path parameters, request body validation, HTTP 422 validation errors, Pydantic model conversion methods, and custom middleware for generating unique request IDs.

## 2. Objectives

- Create GET and POST API endpoints.
- Implement path parameters using FastAPI.
- Define request and response models using Pydantic.
- Validate message length using `Field()`.
- Understand `model_validate()` and `model_dump()`.
- Handle HTTP 422 validation errors.
- Implement custom middleware.
- Add an `X-Request-ID` response header.
- Test endpoints using Swagger UI and Pytest.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Programming language |
| FastAPI | REST API framework |
| Pydantic | Data validation |
| Uvicorn | ASGI server |
| Pytest | Automated testing |
| HTTPX | API testing support |
| Swagger UI | Interactive API documentation |

## 4. Project Structure

```text
FastAPI-Routes-and-Pydantic-Models/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   └── routes.py
│
├── tests/
│   └── test_api.py
│
├── screenshots/
│   ├── 01_home_endpoint.png
│   ├── 02_session_endpoint.png
│   ├── 03_chat_success.png
│   ├── 04_chat_empty_message_422.png
│   ├── 05_chat_max_length_422.png
│   ├── 06_model_demo.png
│   ├── 07_request_id_header.png
│   ├── 08_swagger_all_endpoints.png
│   └── 09_pytest_results.png
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 5. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/kalyanasundar66/Week5_Day3_SecondHalf-Task--2-FastAPI-Routes-and-Pydantic-Models.git
```

```bash
cd Week5_Day3_SecondHalf-Task--2-FastAPI-Routes-and-Pydantic-Models
```

### Step 2: Create virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

## 6. Run the Application

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

Application URL:

http://127.0.0.1:8000

Interactive Swagger documentation:

http://127.0.0.1:8000/docs

## 7. API Endpoints

### Endpoint 1: GET /

Checks whether the API is running.

Response:

```json
{
  "message": "FastAPI Routes and Pydantic Models API",
  "docs": "/docs",
  "status": "running"
}
```

Expected status: `200 OK`

### Endpoint 2: GET /sessions/{session_id}

Retrieves session information using a path parameter.

Example request:

```http
GET /sessions/101
```

Response:

```json
{
  "session_id": "101",
  "status": "active",
  "message": "Session 101 retrieved successfully"
}
```

Expected status: `200 OK`

### Endpoint 3: POST /chat

Accepts a user message using a Pydantic request body.

Request:

```json
{
  "message": "Hello FastAPI"
}
```

Response:

```json
{
  "reply": "You said: Hello FastAPI",
  "message_length": 13
}
```

Expected status: `200 OK`

### Endpoint 4: GET /model-demo

Demonstrates Pydantic model validation and dictionary conversion.

Response:

```json
{
  "message": "Hello FastAPI"
}
```

Expected status: `200 OK`

## 8. Pydantic Models

### ChatRequest

```python
class ChatRequest(BaseModel):
    message: str = Field(
        min_length=1,
        max_length=2000,
        description="Message sent by the user"
    )
```

Validation constraints:

- Minimum message length: 1 character.
- Maximum message length: 2000 characters.
- Empty messages are rejected.
- Messages exceeding 2000 characters are rejected.

### ChatResponse

```python
class ChatResponse(BaseModel):
    reply: str
    message_length: int
```

Defines the structure of the response returned by the chat endpoint.

## 9. Pydantic Methods

### model_validate()

Validates raw Python data and creates a Pydantic model instance.

Example:

```python
chat_request = ChatRequest.model_validate({
    "message": "Hello FastAPI"
})
```

Purpose:
- Validates incoming data.
- Checks the defined field constraints.
- Creates a Pydantic model instance.

### model_dump()

Converts a Pydantic model instance into a Python dictionary.

Example:

```python
request_data = chat_request.model_dump()
```

Purpose:
- Converts model data into dictionary format.
- Makes accessing and processing data easier.
- Helps prepare data for further application processing.

## 10. HTTP 422 Validation Testing

### Test 1: Empty message

Request:

```json
{
  "message": ""
}
```

Expected response:

```json
{
  "detail": [
    {
      "type": "string_too_short",
      "loc": ["body", "message"],
      "msg": "String should have at least 1 character",
      "input": "",
      "ctx": {
        "min_length": 1
      }
    }
  ]
}
```

Expected status: `422 Unprocessable Entity`

### Test 2: Message exceeding maximum length

Request contains 2001 characters.

Expected validation message:

```text
String should have at most 2000 characters
```

Expected status: `422 Unprocessable Entity`

## 11. Custom Middleware – X-Request-ID

The application implements custom HTTP middleware to generate a unique UUID for each request.

Implementation:

```python
@app.middleware("http")
async def add_request_id(request: Request, call_next):

    request_id = str(uuid4())

    response = await call_next(request)

    response.headers["X-Request-ID"] = request_id

    return response
```

Features:

- Generates a unique request ID.
- Adds the ID to every HTTP response.
- Helps identify and trace individual API requests.
- Returns the ID through the `X-Request-ID` response header.

## 12. Automated Testing

The project uses Pytest and FastAPI TestClient.

Run all tests:

```bash
python -m pytest -v
```

### Test Cases

| Test | Description | Result |
|---|---|---|
| test_home_endpoint | Home endpoint | PASSED |
| test_get_session | Session retrieval | PASSED |
| test_chat_success | Valid chat message | PASSED |
| test_chat_empty_message | Empty message validation | PASSED |
| test_chat_message_too_long | Maximum length validation | PASSED |
| test_model_demo | Pydantic model demonstration | PASSED |
| test_request_id_header | Middleware response header | PASSED |

### Final Test Results

**7 tests passed successfully.**

A non-blocking Starlette/httpx deprecation warning was reported during testing.

## 13. Screenshots and Execution Evidence

### Swagger API Documentation

![Swagger API Documentation](screenshots/08_swagger_all_endpoints.png)

### Home Endpoint

![Home Endpoint](screenshots/01_home_endpoint.png)

### Session Endpoint

![Session Endpoint](screenshots/02_session_endpoint.png)

### Chat Endpoint – Successful Request

![Chat Success](screenshots/03_chat_success.png)

### Empty Message – HTTP 422

![Empty Message Validation](screenshots/04_chat_empty_message_422.png)

### Maximum Length Validation – HTTP 422

![Maximum Length Validation](screenshots/05_chat_max_length_422.png)

### Pydantic Model Demonstration

![Model Demo](screenshots/06_model_demo.png)

### Request ID Middleware

![Request ID Header](screenshots/07_request_id_header.png)

### Automated Test Results

![Pytest Results](screenshots/09_pytest_results.png)

## 14. Concepts Learned

- FastAPI application initialization.
- GET and POST route creation.
- Path parameter handling.
- Request body processing.
- Pydantic BaseModel.
- Field-based data validation.
- `model_validate()` and `model_dump()`.
- HTTP 422 validation responses.
- Custom HTTP middleware.
- UUID generation.
- HTTP response headers.
- Swagger UI API testing.
- Automated testing using Pytest.

## 15. Conclusion

Successfully implemented a FastAPI application with multiple REST endpoints, Pydantic request and response models, input validation, and custom request-ID middleware.

Verified all four API endpoints through Swagger UI and successfully executed seven automated tests using Pytest.

This project strengthened my understanding of FastAPI routing, data validation, middleware implementation, and API testing.

---

**Project:** Week 5 – Day 3 – Second Half – Task 2

**GitHub:** https://github.com/kalyanasundar66/Week5_Day3_SecondHalf-Task--2-FastAPI-Routes-and-Pydantic-Models