# AccuKnox User Management Automation Tests

Automated End-to-End tests for OrangeHRM using Playwright (Python)

## Scenarios Covered
✔ Login  
✔ Navigate to Admin  
✔ Add User  
✔ Search User  
✔ Edit User  
✔ Validate Updates  
✔ Delete User  

## Setup Instructions
```bash
pip install pytest pytest-playwright
playwright install
pytest tests/ --headed
