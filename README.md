# REST API Testing Framework

A professional REST API test automation framework built with **Python + Requests + PyTest**, testing [JSONPlaceholder](https://jsonplaceholder.typicode.com) — a free public REST API for testing and prototyping.

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.11 | Programming language |
| Requests | HTTP client for API calls |
| PyTest | Test framework |
| pytest-html | HTML test reports |
| GitHub Actions | CI/CD pipeline |

---

## Project Structure

```
api_testing_framework/
├── utils/
│   ├── base_api.py        # Common HTTP methods & assertions
│   ├── posts_api.py       # Posts endpoint module
│   ├── users_api.py       # Users endpoint module
│   └── comments_api.py    # Comments endpoint module
├── tests/
│   ├── test_posts_api.py      # 20 test cases
│   ├── test_users_api.py      # 13 test cases
│   └── test_comments_api.py   # 10 test cases
├── reports/               # HTML reports (auto-generated)
├── .github/workflows/
│   └── api_tests.yml      # GitHub Actions CI/CD
├── conftest.py            # Fixtures and test data
├── pytest.ini             # PyTest configuration
├── requirements.txt       # Dependencies
└── README.md
```

---

## Test Coverage

| Module | Endpoint | Test Cases | Methods Covered |
|---|---|---|---|
| Posts | /posts | 20 | GET, POST, PUT, PATCH, DELETE |
| Users | /users | 13 | GET, POST |
| Comments | /comments | 10 | GET, POST |
| **Total** | | **43** | All HTTP methods |

### What is Tested
- ✅ Status codes (200, 201, 404)
- ✅ Response body structure and field validation
- ✅ Response time performance (< 3 seconds)
- ✅ Data integrity (IDs, emails, field values)
- ✅ Parametrized tests for multiple inputs
- ✅ Negative tests (invalid IDs → 404)

---

## Setup & Run

### 1. Clone the repository
```bash
git clone https://github.com/MalaRamBabu/api-testing-framework.git
cd api-testing-framework
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run all tests
```bash
pytest
```

### 4. Run specific module
```bash
pytest tests/test_posts_api.py
pytest tests/test_users_api.py
pytest tests/test_comments_api.py
```

### 5. Run with HTML report
```bash
pytest --html=reports/test_report.html --self-contained-html
```

---

## CI/CD — GitHub Actions
Tests run automatically on every push to `main` branch.

---

## Author

**Mala Ram Babu**
Senior QA Automation Engineer | 4+ Years Experience
[LinkedIn](https://www.linkedin.com/in/mala-ram-babu) | [GitHub](https://github.com/MalaRamBabu)
