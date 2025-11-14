# Render Deployment Guide

## Prerequisites

- Render account with GitHub connected
- PostgreSQL add-on in Render
- Environment variables set up

## Deployment Steps

### 1. Create Backend Web Service

1. Go to Render Dashboard
2. Click "+ New" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Name**: `shop-backend`
   - **Environment**: `Python 3.11`
   - **Build Command**: 
     ```
     cd backend && pip install -r requirements.txt
     ```
   - **Start Command**: 
     ```
     cd backend && gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT
     ```
   - **Plan**: Standard (minimum)

5. Add Environment Variables:
   - `SECRET_KEY`: Generate with `openssl rand -hex 32`
   - `COOKIE_DOMAIN`: Your backend domain (e.g., `api.yourdomain.com`)
   - `FRONTEND_ORIGIN`: Your frontend URL (e.g., `https://app.yourdomain.com`)
   - `ACCESS_TOKEN_EXPIRE_MINUTES`: 15
   - `REFRESH_TOKEN_EXPIRE_DAYS`: 7
   - `DEBUG`: false

6. Add PostgreSQL Add-on:
   - Click "Create Database"
   - Render will auto-populate `DATABASE_URL`

7. Deploy

### 2. Run Database Migrations

After first deploy:

1. Go to Backend Web Service
2. Click "Shell"
3. Run:
   ```bash
   cd backend && alembic upgrade head
   ```

4. Or use the migration job (see below)

### 3. Create Frontend Static Site

1. Go to Render Dashboard
2. Click "+ New" → "Static Site"
3. Connect your GitHub repository
4. Configure:
   - **Name**: `shop-frontend`
   - **Build Command**: 
     ```
     cd frontend && npm install && npm run build
     ```
   - **Publish Directory**: `frontend/dist`

5. Add Environment Variables:
   - `VITE_API_URL`: Your backend service URL (e.g., `https://shop-backend.onrender.com`)

6. Deploy

### 4. Optional: Create Migration Job

For automated migrations on each deploy:

1. Go to Render Dashboard
2. Click "+ New" → "Background Worker"
3. Configure:
   - **Name**: `shop-migrate`
   - **Environment**: `Python 3.11`
   - **Build Command**: 
     ```
     cd backend && pip install -r requirements.txt
     ```
   - **Start Command**: 
     ```
     cd backend && alembic upgrade head
     ```

4. Set same environment variables as backend
5. Deploy

**Note**: This job will run automatically during each deploy before the web service starts.

## Environment Variables Summary

### Backend (Web Service)

```
DATABASE_URL=postgresql://...    # Auto-populated by Render
SECRET_KEY=your-secret-key-here
COOKIE_DOMAIN=api.yourdomain.com
FRONTEND_ORIGIN=https://app.yourdomain.com
ACCESS_TOKEN_EXPIRE_MINUTES=15
REFRESH_TOKEN_EXPIRE_DAYS=7
DEBUG=false
COOKIE_SECURE=true
COOKIE_SAMESITE=none
```

### Frontend (Static Site)

```
VITE_API_URL=https://shop-backend.onrender.com
```

## Custom Domain Setup

1. Get your Render service URL (e.g., `shop-backend.onrender.com`)
2. Go to Render Dashboard → Service → Settings → Custom Domain
3. Add your domain and follow DNS instructions
4. Update `COOKIE_DOMAIN` and `FRONTEND_ORIGIN` after domain is set

**Best Practice**: Use subdomains:
- Backend: `api.yourdomain.com`
- Frontend: `app.yourdomain.com`
- Set `COOKIE_DOMAIN=.yourdomain.com`

## Health Checks

Backend includes health endpoint: `GET /health`

Render will use this to monitor service health automatically.

## Scaling

- **Starter Plan**: $7/month - free tier backup
- **Standard Plan**: $12/month - recommended for production
- **Pro Plan**: $49+/month - high traffic

## Monitoring & Logs

View logs in Render:
1. Go to Web Service
2. Click "Logs" tab
3. Filter by time/level as needed

## Troubleshooting

### Database Connection Issues
- Check `DATABASE_URL` format
- Verify PostgreSQL add-on is provisioned
- Run migrations in Shell tab

### CORS Errors
- Verify `FRONTEND_ORIGIN` matches frontend URL exactly
- Check backend `FRONTEND_ORIGIN` env var is set

### Cookies Not Working
- Ensure `COOKIE_SECURE=true` and `COOKIE_SAMESITE=none`
- Custom domain required for cross-site cookies
- Add both frontend and API to same root domain

### Build Failures
- Check build logs in Render
- Verify `requirements.txt` and `package.json` exist
- Test build locally with Docker first
