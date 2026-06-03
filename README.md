# REST API Test Suite

Automated test suite for a public REST API built with Python and pytest.

**Author:** Emiliano Santa Cruz
**Stack:** Python · pytest · requests
**API Under Test:** JSONPlaceholder (https://jsonplaceholder.typicode.com)

---

## What This Project Tests

**GET /posts** — Status code, list structure, field validation, 404 handling
**POST /posts** — Status 201, response body, payload reflection
**PUT /posts/:id** — Status 200, updated values in response
**DELETE /posts/:id** — Status 200, empty response body
**GET /users** — Status code, count, field structure, email validation
**GET /comments** — Filtering by postId, data integrity, email format
**Response time** — All key endpoints respond under 3 seconds

Total: 24 tests

---

## How to Run

1. Clone the repository
git clone https://github.com/Emiliano2714/api-test-suite

2. Install dependencies
pip install -r requirements.txt

3. Run all tests
pytest tests/ -v

---

## Concepts Demonstrated

- HTTP methods: GET, POST, PUT, DELETE
- Status code validation: 200, 201, 404
- Response body and field validation
- Negative testing: non-existent resources, empty payloads
- Query parameter filtering
- Response time assertions
- Test organization with pytest classes
