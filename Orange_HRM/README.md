# Orange HRM Automation Framework

A clean and maintainable test automation framework built with Selenium, Python, and Pytest following Page Object Model (POM) principles.

## Project Structure

```
Orange_HRM/
├── core/                    # Core classes and base implementations
│   ├── __init__.py
│   └── base_page.py         # Base page class with common methods
├── pages/                   # Page Object Models
│   ├── __init__.py
│   ├── login_page.py        # Login page object
│   └── dashboard_page.py    # Dashboard page object
├── Tests/                   # Test cases
│   ├── __init__.py
│   ├── test_login.py        # Login tests
│   └── test_dashboard.py    # Dashboard tests
├── utils/                   # Utilities and helpers
│   ├── __init__.py
│   └── logger.py            # Logging utility
├── conftest.py              # Pytest configuration and fixtures
├── requirements.txt         # Python dependencies
├── pytest.ini               # Pytest configuration
└── README.md                # This file
```

## Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. Clone the repository:
```bash
git clone <repo_url>
cd Orange_HRM
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running Tests

Run all tests:
```bash
pytest
```

Run specific test file:
```bash
pytest Tests/test_login.py
```

Run specific test class:
```bash
pytest Tests/test_login.py::TestLogin
```

Run specific test method:
```bash
pytest Tests/test_login.py::TestLogin::test_login_success
```

Run with HTML report:
```bash
pytest --html=report.html
```

Run with coverage:
```bash
pytest --cov=pages --cov=core --cov-report=html
```

## Page Object Model Implementation

Each page is represented as a class that:
- Inherits from `BasePage`
- Contains locators as class constants
- Provides methods for user interactions
- Uses explicit waits for element interaction

### Example: LoginPage
```python
class LoginPage(BasePage):
    USERNAME_TEXTBOX = (By.NAME, "username")
    
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
```

## Best Practices

1. **Locators**: Use meaningful constant names in UPPERCASE
2. **Methods**: Name methods based on user actions (click_login, enter_password)
3. **Waits**: Use explicit waits from BasePage methods
4. **Tests**: Organize tests in classes for better structure
5. **Assertions**: Keep assertions clear and specific

## CI/CD Integration

To integrate with CI/CD pipelines, use:
```bash
pytest --junit-xml=results.xml --html=report.html --cov=pages --cov-report=xml
```

## Contributing

Follow these guidelines:
- Use POM principles for new pages
- Write descriptive test names
- Add docstrings to methods and classes
- Keep tests independent and isolated
