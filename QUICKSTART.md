# Quick Reference

## Start Local Development (Docker)

```bash
docker-compose up -d
docker-compose exec backend python -m app.seed
```

**Access:**
- Frontend: http://localhost:5173
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs
- Database: postgres://shop_user:shop_password@localhost:5432/shop_db

**Demo Credentials:**
- admin@shop.com / admin123
- manager@shop.com / manager123
- cashier@shop.com / cashier123

## Project Structure

```
simple-shop-management-system/
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── main.py         # App entry point
│   │   ├── config.py       # Settings
│   │   ├── db.py           # Database setup
│   │   ├── models.py       # SQLAlchemy models
│   │   ├── schemas.py      # Pydantic schemas
│   │   ├── security.py     # Auth helpers
│   │   ├── dependencies.py # Dependency injection
│   │   ├── crud.py         # Database operations
│   │   ├── api_auth.py     # Auth endpoints
│   │   ├── api_products.py # Product endpoints
│   │   ├── api_sales.py    # Sales endpoints
│   │   └── seed.py         # Seed script
│   ├── alembic/            # Database migrations
│   ├── requirements.txt    # Python dependencies
│   ├── Dockerfile          # Production image
│   └── .env.example        # Environment template
├── frontend/               # React + Vite
│   ├── src/
│   │   ├── main.jsx        # Entry point
│   │   ├── App.jsx         # Main component
│   │   ├── api/client.js   # API client
│   │   ├── contexts/       # React context
│   │   ├── pages/          # Page components
│   │   ├── components/     # UI components
│   │   ├── App.css         # Styles
│   │   └── main.css        # Global styles
│   ├── index.html          # HTML template
│   ├── package.json        # Dependencies
│   ├── vite.config.js      # Vite config
│   └── Dockerfile          # Production image
├── docker-compose.yml      # Local dev setup
├── render.yaml             # Render deployment
├── README.md               # Main documentation
├── DEVELOPMENT.md          # Setup guide
├── ARCHITECTURE.md         # Design docs
├── RENDER_DEPLOYMENT.md    # Production guide
├── CONTRIBUTING.md         # Contribution guide
├── CHANGELOG.md            # Version history
└── LICENSE                 # MIT License
```

## Key Technologies

**Backend**
- FastAPI 0.104.1
- SQLAlchemy 2.0.23
- PostgreSQL / SQLite
- Alembic (migrations)
- bcrypt (password hashing)
- python-jose (JWT)

**Frontend**
- React 18.2.0
- React Router 6.18.0
- Vite 5.0.0
- Recharts (charts)
- Lucide Icons
- Axios (HTTP client)

**Deployment**
- Docker & Docker Compose
- Render (hosting)
- GitHub Actions (CI)

## Common Commands

### Development

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f backend

# Seed database
docker-compose exec backend python -m app.seed

# Database access
docker-compose exec postgres psql -U shop_user -d shop_db

# Stop services
docker-compose down
```

### Database

```bash
# Create migration
docker-compose exec backend alembic revision --autogenerate -m "message"

# Run migrations
docker-compose exec backend alembic upgrade head

# View history
docker-compose exec backend alembic history

# Downgrade
docker-compose exec backend alembic downgrade -1
```

### Backend

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest

# Start server
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Development
npm run dev

# Build
npm run build

# Preview
npm run preview
```

## API Endpoints

### Authentication
```
POST   /api/auth/register
POST   /api/auth/login
POST   /api/auth/refresh
POST   /api/auth/logout
GET    /api/auth/me
```

### Products
```
GET    /api/products
POST   /api/products (manager+)
GET    /api/products/{id}
PUT    /api/products/{id} (manager+)
DELETE /api/products/{id} (manager+)
```

### Sales
```
GET    /api/sales
POST   /api/sales (cashier+)
GET    /api/sales/{id}
GET    /api/sales/stats/daily (manager+)
GET    /api/sales/stats/monthly (manager+)
```

## Environment Variables

### Backend (.env)
```
DATABASE_URL=sqlite:///./shop.db
SECRET_KEY=your-secret-key
COOKIE_DOMAIN=localhost
FRONTEND_ORIGIN=http://localhost:5173
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7
DEBUG=true
```

### Frontend (.env.local)
```
VITE_API_URL=http://localhost:8000
```

## Deployment to Render

1. Push to GitHub
2. Create Web Service (backend) - auto-connects
3. Create Static Site (frontend)
4. Add PostgreSQL add-on
5. Set environment variables
6. Run migrations

See RENDER_DEPLOYMENT.md for detailed steps.

## Features

✅ Two-cookie HttpOnly auth
✅ Role-based access control (admin/manager/cashier)
✅ Product inventory management
✅ Sales transaction tracking
✅ Daily/monthly analytics
✅ Responsive React UI
✅ Dark mode support (extensible)
✅ Full API documentation
✅ Docker support
✅ Production-ready

## Troubleshooting

**CORS errors**
→ Check FRONTEND_ORIGIN matches frontend URL

**Auth not working**
→ Check cookies in DevTools (Application → Cookies)
→ Verify token in Network tab

**Database connection failed**
→ Check DATABASE_URL
→ Verify PostgreSQL running (if using)

**Build errors**
→ Check requirements.txt and package.json
→ Run `docker-compose build --no-cache`

## Support

- 📖 Documentation: See README.md and DEVELOPMENT.md
- 🏗️ Architecture: See ARCHITECTURE.md
- 🚀 Deployment: See RENDER_DEPLOYMENT.md
- 🤝 Contributing: See CONTRIBUTING.md
- 📝 Changes: See CHANGELOG.md

## License

MIT - See LICENSE file
