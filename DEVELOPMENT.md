# Development Setup Guide

## Quick Start with Docker Compose

### Prerequisites
- Docker & Docker Compose installed
- Git

### Steps

1. **Clone the repository**
   ```bash
   git clone <repo-url>
   cd simple-shop-management-system
   ```

2. **Start services**
   ```bash
   docker-compose up -d
   ```

3. **Seed initial data**
   ```bash
   docker-compose exec backend python -m app.seed
   ```

4. **Access the app**
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Demo Users

| Email | Password | Role |
|-------|----------|------|
| admin@shop.com | admin123 | Admin |
| manager@shop.com | manager123 | Manager |
| cashier@shop.com | cashier123 | Cashier |

### Useful Commands

```bash
# View logs
docker-compose logs -f backend

# Access database
docker-compose exec postgres psql -U shop_user -d shop_db

# Stop services
docker-compose down

# Rebuild images
docker-compose build --no-cache

# Run migrations
docker-compose exec backend alembic upgrade head

# Create new migration
docker-compose exec backend alembic revision --autogenerate -m "your message"
```

---

## Manual Setup (without Docker)

### Backend Setup

**Prerequisites**
- Python 3.10+
- PostgreSQL (optional, SQLite for dev)

**Steps**

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate (Linux/Mac)
source venv/bin/activate

# Activate (Windows PowerShell)
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Run migrations
alembic upgrade head

# Seed database
python -m app.seed

# Start server
uvicorn app.main:app --reload
```

Server runs at http://localhost:8000

### Frontend Setup

**Prerequisites**
- Node.js 18+
- npm/yarn

**Steps**

```bash
cd frontend

# Install dependencies
npm install

# Create .env file (optional)
cp .env.example .env.local

# Start dev server
npm run dev
```

Frontend runs at http://localhost:5173

---

## Database

### Using SQLite (default)
No additional setup needed. Database file: `backend/shop.db`

### Using PostgreSQL

1. **Install PostgreSQL**
   ```bash
   # macOS
   brew install postgresql
   
   # Windows: Download from postgresql.org
   # Linux: sudo apt-get install postgresql
   ```

2. **Update .env**
   ```
   DATABASE_URL=postgresql://username:password@localhost:5432/shop_db
   ```

3. **Create database**
   ```bash
   createdb -U postgres shop_db
   ```

---

## API Endpoints Reference

### Authentication
- `POST /api/auth/register` - Register user
- `POST /api/auth/login` - Login
- `POST /api/auth/refresh` - Refresh token
- `POST /api/auth/logout` - Logout
- `GET /api/auth/me` - Current user

### Products
- `GET /api/products` - List products
- `POST /api/products` - Create product (manager+)
- `GET /api/products/{id}` - Get product
- `PUT /api/products/{id}` - Update product (manager+)
- `DELETE /api/products/{id}` - Delete product (manager+)

### Sales
- `GET /api/sales` - List sales
- `POST /api/sales` - Create sale (cashier+)
- `GET /api/sales/{id}` - Get sale
- `GET /api/sales/stats/daily` - Daily stats (manager+)
- `GET /api/sales/stats/monthly` - Monthly stats (manager+)

---

## Debugging

### Backend

**View API Documentation**
- Visit http://localhost:8000/docs (Swagger UI)
- Visit http://localhost:8000/redoc (ReDoc)

**Check Logs**
```bash
# With docker
docker-compose logs -f backend

# Without docker
uvicorn app.main:app --reload --log-level debug
```

**Database Inspection**
```bash
# SQLite
sqlite3 backend/shop.db

# PostgreSQL
psql -U shop_user -d shop_db

# Tables
\dt

# Queries
SELECT * FROM users;
SELECT * FROM products;
SELECT * FROM sales;
```

### Frontend

**React DevTools**
- Install React DevTools browser extension
- Check component state and props
- View component tree

**Network Inspector**
- Open browser DevTools (F12)
- Go to Network tab
- Check API requests and responses
- Look for auth cookie in requests

**Console Errors**
- Open browser DevTools
- Check Console tab for JavaScript errors
- Look for API error responses

---

## Testing

### Backend Tests

```bash
cd backend
pip install pytest pytest-cov

# Run tests
pytest

# With coverage
pytest --cov=app

# Specific test file
pytest tests/test_auth.py
```

### Frontend Tests

```bash
cd frontend
npm install

# Run tests
npm test

# With coverage
npm test -- --coverage
```

---

## Environment Variables

### Backend (.env)

```
# Database
DATABASE_URL=sqlite:///./shop.db
# or
DATABASE_URL=postgresql://user:pass@localhost/dbname

# Security
SECRET_KEY=generate-with-openssl-rand-hex-32
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7

# Cookies
COOKIE_DOMAIN=localhost
COOKIE_SECURE=false
COOKIE_SAMESITE=lax

# CORS
FRONTEND_ORIGIN=http://localhost:5173

# App
DEBUG=true
```

### Frontend (.env.local)

```
VITE_API_URL=http://localhost:8000
```

---

## Production Checklist

Before deploying to production:

- [ ] Set `DEBUG=false`
- [ ] Set `COOKIE_SECURE=true`
- [ ] Generate new `SECRET_KEY` with `openssl rand -hex 32`
- [ ] Set proper `FRONTEND_ORIGIN` (HTTPS URL)
- [ ] Set `COOKIE_DOMAIN` to your domain
- [ ] Use managed PostgreSQL (not SQLite)
- [ ] Enable HTTPS
- [ ] Set up proper logging
- [ ] Configure backups
- [ ] Run database migrations
- [ ] Test auth flow end-to-end
- [ ] Set up monitoring/alerts

---

## Troubleshooting

### CORS errors
- Check `FRONTEND_ORIGIN` matches frontend URL
- Verify credentials are included in fetch calls
- Check backend CORS middleware is configured

### Auth not working
- Check cookies are being set (DevTools → Application → Cookies)
- Verify tokens are valid (decode JWT at jwt.io)
- Check token expiry times
- Test login endpoint directly with curl

### Database errors
- Verify connection string in `DATABASE_URL`
- Check database server is running
- Run migrations: `alembic upgrade head`
- Check user permissions

### Performance issues
- Check API response times in Network tab
- Monitor database query times
- Use database indexing for large tables
- Implement caching for frequently accessed data

---

## Support

For issues:
1. Check logs: `docker-compose logs -f backend`
2. Check browser DevTools
3. Review API documentation at `/docs`
4. Check GitHub issues
5. Create new issue with detailed reproduction steps
