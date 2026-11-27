# CloudeCube - Security-Enhanced Python Project

A Python Flask application with security best practices applied.

## Status

✅ **Security Hardened** - All critical vulnerabilities have been fixed

See [CHANGELOG.md](CHANGELOG.md) for details of the security fixes.

## Quick Start (After v1.0.0)

### Prerequisites

```bash
pip install flask bcrypt requests
```

### Environment Variables Required

Before running, set these environment variables:

```bash
# Required
export API_KEY="your-api-key-here"
export DATABASE_PASSWORD="your-db-password-here"
export SECRET_KEY="your-secret-key-here"

# Optional (with secure defaults)
export DEBUG=false
export ALLOWED_HOSTS="localhost,127.0.0.1"
```

### Running the App

```bash
python app.py
```

The app will run on `http://127.0.0.1:5000`

## Security Features

### Fixed Vulnerabilities

| Issue | Status | Fix Applied |
|-------|--------|-------------|
| SQL Injection | ✅ Fixed | Parameterized queries |
| Command Injection | ✅ Fixed | Disabled exec endpoint |
| Hardcoded Secrets | ✅ Fixed | Environment variables |
| Weak Password Hashing | ✅ Fixed | bcrypt |
| IDOR | ✅ Fixed | Authorization checks |
| Missing Input Validation | ✅ Fixed | validate_input() function |
| Insecure Cookies | ✅ Fixed | SESSION_COOKIE_SECURE = True |
| Debug Mode | ✅ Fixed | DEBUG = False |

### Security Utilities

```python
# Input validation
from app import validate_input
validate_input(user_data)  # Raises ValueError if invalid

# Rate limited notification
from auth import send_notification
send_notification(email, message)  # Max 5 calls/minute
```

### New Endpoints

| Endpoint | Method | Security Features |
|----------|--------|-------------------|
| `/search` | GET | Sanitized query, returns SQL template |
| `/user/<id>` | GET | Requires auth + IDOR protection |
| `/api/data` | POST | Input validation + JSON schema check |

## What Changed After Security Review

1. **config.py**
   - Removed all hardcoded credentials
   - Added environment variable loading
   - Enabled secure defaults

2. **app.py**
   - Disabled dangerous `/exec` endpoint
   - Added authentication middleware
   - Added input validation

3. **auth.py**
   - Upgraded to bcrypt for password hashing
   - Added rate limiting
   - Secure token generation

## Deployment Checklist

- [ ] Set all required environment variables
- [ ] Generate strong SECRET_KEY: `python -c "import secrets; print(secrets.token_hex(32))"`
- [ ] Configure HTTPS (required for secure cookies)
- [ ] Set up proper database backups
- [ ] Review ALLOWED_HOSTS for production

## License

MIT License

## Contributing

1. Run the security review before submitting PRs: `/security-review`
2. Ensure all secrets are in environment variables
3. Follow the existing code patterns