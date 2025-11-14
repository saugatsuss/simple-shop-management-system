# Architecture & Security

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    RENDER DEPLOYMENT                         │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────┐  │
│  │  Static Site     │  │  Web Service     │  │ Postgres │  │
│  │  (React/Vite)    │  │  (FastAPI)       │  │  DB      │  │
│  │  app.render.com  │──│ api.render.com   ├──┤          │  │
│  │                  │  │                  │  │          │  │
│  └──────────────────┘  └──────────────────┘  └──────────┘  │
│         │                    │                       │       │
│         └────────┬───────────┘                       │       │
│                  │ HTTPS                            │       │
│                  │ (credentials included)           │       │
│                  └─────────────────────────────────┘       │
└─────────────────────────────────────────────────────────────┘

         ┌─ User's Browser ─┐
         │  - React App     │
         │  - Auth Context  │
         │  - API Client    │
         │  - Cookies       │
         └──────────────────┘
```

## Authentication Flow

### Login Process

```
1. User enters email + password in Login form
2. Frontend sends POST /api/auth/login
3. Backend validates credentials with bcrypt
4. Backend generates:
   - access_token (JWT, 15 min, HttpOnly cookie)
   - refresh_token (JWT, 7 day, HttpOnly cookie)
5. Cookies set in response with:
   - HttpOnly flag (prevents XSS access)
   - Secure flag (HTTPS only)
   - SameSite=None (cross-site requests)
6. Frontend receives tokens in cookies automatically
7. Frontend redirects to /dashboard
```

### Protected Request

```
1. Frontend calls protected endpoint (e.g., GET /api/products)
2. Browser automatically includes cookies (credentials: 'include')
3. Backend receives request
4. Backend validates access_token from cookie
5. If valid: Request proceeds
6. If invalid: Returns 401 Unauthorized
```

### Token Refresh

```
1. Frontend gets 401 response
2. Frontend calls POST /api/auth/refresh
3. Backend validates refresh_token from cookie
4. Backend issues new access_token (still 15 min)
5. Browser includes new access_token in cookie
6. Frontend retries original request
```

### Logout

```
1. User clicks Logout
2. Frontend calls POST /api/auth/logout
3. Backend clears both cookies from response
4. Frontend redirects to /login
5. All future requests without valid tokens
```

## Security Features

### 1. Two-Cookie HttpOnly Auth
- **Access Token**: Short-lived (15 min), frequently rotated
- **Refresh Token**: Long-lived (7 days), used to get new access tokens
- **HttpOnly**: Cannot be accessed by JavaScript (prevents XSS theft)
- **Secure**: Only transmitted over HTTPS
- **SameSite=None**: Allows cross-site requests (needed for Render domains)

### 2. Password Security
- Bcrypt hashing (cost factor: 12)
- Never stored in plain text
- Passwords validated against hash

### 3. JWT Tokens
- Signed with SECRET_KEY (256-bit random)
- Include user_id and email
- Include expiration time (exp)
- Include token type (access/refresh)
- Cannot be forged without SECRET_KEY

### 4. Role-Based Access Control (RBAC)
- Users have role: admin, manager, or cashier
- Endpoints check role before executing
- Examples:
  - Only managers/admins can create products
  - Cashiers can only see their own sales
  - Only managers/admins can view stats

### 5. Input Validation
- Pydantic schemas validate all inputs
- Type checking enforced
- Email validation
- Password minimum 8 characters
- Numeric fields checked for ranges

### 6. CORS Protection
- Only `FRONTEND_ORIGIN` can access API
- Credentials required (`credentials: 'include'`)
- Wildcard origins disabled

### 7. SQL Injection Prevention
- SQLAlchemy ORM used (parameterized queries)
- No raw SQL strings
- User input never concatenated into queries

### 8. Rate Limiting (Recommended Addition)
```python
from slowapi import Limiter
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)
limiter.limit("5/minute")(login_endpoint)
```

## Data Model

### Users Table
```
id (int, PK)
email (string, unique)
username (string, unique)
hashed_password (string)
role (enum: admin, manager, cashier)
is_active (bool)
created_at (datetime)
updated_at (datetime)
```

### Products Table
```
id (int, PK)
name (string)
description (text)
sku (string, unique)
price (float)
cost (float)
quantity (int)
category (string)
is_active (bool)
created_at (datetime)
updated_at (datetime)
```

### Sales Table
```
id (int, PK)
cashier_id (int, FK)
total_amount (float)
discount (float)
final_amount (float)
payment_method (string)
notes (text)
created_at (datetime)
updated_at (datetime)
```

### SaleItems Table
```
id (int, PK)
sale_id (int, FK)
product_id (int, FK)
quantity (int)
unit_price (float)
subtotal (float)
created_at (datetime)
```

## Error Handling

### HTTP Status Codes
- 200: Success
- 201: Created
- 204: No Content
- 400: Bad Request (validation error)
- 401: Unauthorized (invalid/expired token)
- 403: Forbidden (insufficient permissions)
- 404: Not Found
- 500: Server Error

### Error Response Format
```json
{
  "detail": "Error message describing what went wrong"
}
```

## Environment Variable Security

### Backend
- `SECRET_KEY`: 256-bit random (generate: `openssl rand -hex 32`)
- Never commit `.env` file
- Use Render secrets manager for production
- Rotate SECRET_KEY periodically

### Cookie Domain
- **Local dev**: `localhost` (no domain restriction)
- **Production with domain**: `.yourdomain.com` (all subdomains)
- **Production without domain**: Leave blank (site-only cookies)

## Deployment Considerations

### HTTPS Required
- All cookies with `Secure` flag require HTTPS
- Render provides free HTTPS
- Custom domains get automatic SSL

### Database Security
- Credentials in connection string
- Managed database (Render handles backups)
- Never store in version control
- Use environment variables

### Secrets Management
- SECRET_KEY never in repo
- Use Render Dashboard for env vars
- Rotate SECRET_KEY if exposed
- Update all tokens after rotation

## Monitoring & Logging

### What to Monitor
- Failed login attempts
- 401 errors (auth failures)
- 403 errors (permission denials)
- Database connection errors
- API response times

### Logging Setup
```python
import logging
logger = logging.getLogger(__name__)

logger.warning(f"Failed login for: {email}")
logger.error(f"Database error: {error}")
```

## Future Enhancements

1. **Rate Limiting**: Prevent brute-force attacks
   ```python
   @limiter.limit("5/minute")
   def login():
       ...
   ```

2. **MFA (Multi-Factor Auth)**: SMS/TOTP codes

3. **Audit Logging**: Track all user actions

4. **API Keys**: For third-party integrations

5. **OAuth**: Google/GitHub login

6. **Session Timeout**: Force logout after inactivity

7. **Password Reset**: Secure token-based flow

8. **Email Verification**: Confirm user email address

## Compliance

- GDPR: Implement data export/delete
- PCI DSS: Don't store credit card data
- HIPAA: If handling health data
- SOC 2: For enterprise customers

## Incident Response

### If SECRET_KEY exposed:
1. Generate new SECRET_KEY immediately
2. Update in Render Dashboard
3. All existing tokens become invalid
4. Users must login again
5. Consider alerting users

### If database compromised:
1. Take database offline
2. Rotate all user passwords
3. Audit access logs
4. Restore from backup if available
5. Notify affected users

### If website defaced:
1. Revert to previous stable version
2. Investigate logs for attack vector
3. Patch vulnerability
4. Increase monitoring
