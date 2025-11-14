# Simple Shop Management System

A full-stack web application built with **FastAPI** (backend) + **React/Vite** (frontend) for managing shop inventory, sales, and user authentication.

## Features

- **Two-Cookie HttpOnly Authentication**: Secure auth flow with short-lived access tokens and long-lived refresh tokens
- **Role-Based Access Control**: Support for cashier, manager, and admin roles
- **Product Inventory Management**: Create, read, update, delete products
- **Sales Management**: Track sales transactions with pricing calculations
- **Dashboard & Analytics**: Sales charts and inventory insights
- **Local Development**: SQLite + docker-compose for easy setup
- **Production Ready**: Deployable on Render with managed Postgres

## Architecture

```
├── backend/           # FastAPI application
│   ├── app/
│   │   ├── main.py
│   │   ├── db.py
│   │   ├── models.py
│   │   ├── schemas.py
│   │   ├── crud.py
│   │   ├── security.py
│   │   ├── api_auth.py
│   │   ├── api_products.py
│   │   ├── api_sales.py
│   │   ├── seed.py
│   │   └── dependencies.py
│   ├── alembic/       # Database migrations
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/          # React + Vite application
│   ├── src/
│   │   ├── main.jsx
│   │   ├── App.jsx
│   │   ├── api/
│   │   │   └── client.js
│   │   ├── contexts/
│   │   │   └── AuthContext.jsx
│   │   ├── pages/
│   │   ├── components/
│   │   └── styles/
│   ├── package.json
│   ├── vite.config.js
│   └── Dockerfile
├── docker-compose.yml
├── render.yaml
└── .github/workflows/ # CI/CD
```

## Local Development

### Prerequisites
- Docker & Docker Compose
- Node.js 18+ (for frontend dev without Docker)
- Python 3.10+ (for backend dev without Docker)

### Quick Start with Docker Compose

```bash
docker-compose up -d
```

This starts:
- **Backend**: http://localhost:8000 (FastAPI docs at /docs)
- **Frontend**: http://localhost:5173 (React dev server)
- **Database**: PostgreSQL on localhost:5432

### Manual Setup (without Docker)

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # or: venv\Scripts\activate (Windows)
pip install -r requirements.txt
alembic upgrade head
python -c "from app.seed import seed_data; seed_data()"
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

## Environment Variables

### Backend (.env or render.yaml)
- `DATABASE_URL`: PostgreSQL connection string (auto-set on Render)
- `SECRET_KEY`: JWT secret (generate with `openssl rand -hex 32`)
- `COOKIE_DOMAIN`: Cookie domain (default: `localhost`)
- `FRONTEND_ORIGIN`: Frontend URL for CORS (default: `http://localhost:5173`)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: JWT access token lifetime (default: 15)
- `REFRESH_TOKEN_EXPIRE_DAYS`: Refresh token lifetime (default: 7)
- `DEBUG`: Set to `false` in production

### Frontend (.env.local)
- `VITE_API_URL`: Backend API URL (default: `http://localhost:8000`)

## Authentication Flow

1. **Login**: User sends credentials → backend returns access + refresh tokens in HttpOnly cookies
2. **Protected Requests**: Frontend automatically includes cookies; backend validates access token
3. **Token Rotation**: On 401, frontend calls `/api/auth/refresh` to get new access token
4. **Logout**: Frontend calls `/api/auth/logout` → backend clears cookies

## API Endpoints

### Auth Endpoints
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login (returns cookies)
- `POST /api/auth/refresh` - Refresh access token
- `POST /api/auth/logout` - Logout (clears cookies)
- `GET /api/auth/me` - Get current user

### Product Endpoints
- `GET /api/products` - List products
- `POST /api/products` - Create product (manager+)
- `GET /api/products/{id}` - Get product
- `PUT /api/products/{id}` - Update product (manager+)
- `DELETE /api/products/{id}` - Delete product (manager+)

### Sales Endpoints
- `GET /api/sales` - List sales (with filtering)
- `POST /api/sales` - Create sale (cashier+)
- `GET /api/sales/{id}` - Get sale details
- `GET /api/sales/stats/daily` - Daily sales stats
- `GET /api/sales/stats/monthly` - Monthly sales stats

## Deployment on Render

### Steps

1. **Create Render Account** and connect GitHub
2. **Create Web Service**:
   - Connect repo
   - Build command: `cd backend && pip install -r requirements.txt`
   - Start command: `cd backend && uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - Add environment variables (see above)
   - Add PostgreSQL add-on
3. **Create Static Site** for frontend:
   - Build command: `cd frontend && npm install && npm run build`
   - Publish directory: `frontend/dist`
4. **Run migrations**: After first deploy, use Render Jobs to run `alembic upgrade head`
5. **Update COOKIE_DOMAIN & FRONTEND_ORIGIN** with production URLs

## Security Considerations

- ✅ HttpOnly cookies prevent XSS token theft
- ✅ Secure flag ensures HTTPS-only transmission
- ✅ SameSite=None allows cross-site requests (with credentials)
- ✅ Short access token TTL limits exposure
- ✅ Refresh token rotation on each refresh
- ✅ CORS restricted to `FRONTEND_ORIGIN`
- ✅ Input validation on all endpoints
- ✅ Rate limiting on auth endpoints
- ✅ Password hashing with bcrypt

## Development Tips

- **FastAPI Docs**: Visit `http://localhost:8000/docs` for interactive API explorer
- **Database**: Use `psql` to connect: `psql -h localhost -U shop_user -d shop_db`
- **Logs**: Docker logs: `docker-compose logs -f backend`
- **Hot Reload**: Backend changes auto-reload with uvicorn; frontend with Vite

## Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## License

MIT
