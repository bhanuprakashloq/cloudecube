# Changelog

## v1.0.0 - 2026-11-27

### Security Fixes
- Removed hardcoded API keys and database passwords (now use environment variables)
- Fixed SQL injection vulnerability in search endpoint
- Disabled command injection endpoint
- Fixed IDOR vulnerability in user endpoint
- Added input validation for POST requests
- Replaced MD5 with bcrypt for password hashing
- Added rate limiting to notification endpoint
- Replaced predictable tokens with cryptographically secure generation
- Secured Flask configuration (SSL redirect, cookies, debug mode)
- Restricted ALLOWED_HOSTS

### Added
- `validate_input()` function for input sanitization
- `rate_limit` decorator for API protection

### Changed
- All secrets now loaded from environment variables
- Session cookies now require HTTPS
- Debug mode disabled for production
- Token generation uses `secrets.token_urlsafe(32)`