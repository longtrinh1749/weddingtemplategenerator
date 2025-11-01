# Docker Setup Guide

This guide explains how to run the Wedding Templates application using Docker Compose.

## Prerequisites

- Docker (version 20.10 or higher)
- Docker Compose (version 2.0 or higher)

## Quick Start

1. **Clone and navigate to the project**:
   ```bash
   cd weddingtemplates
   ```

2. **Create environment file** (optional, uses defaults if skipped):
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. **Start all services**:
   ```bash
   docker-compose up -d
   ```

4. **View logs**:
   ```bash
   docker-compose logs -f
   ```

5. **Stop all services**:
   ```bash
   docker-compose down
   ```

## Services

### MongoDB
- **Port**: 27017
- **Database**: weddingtemplates (default)
- **Credentials**: Set in `.env` file or use defaults (admin/password123)
- **Data Persistence**: Data stored in Docker volume `mongodb_data`

### Flask Backend
- **Port**: 5000
- **Health Check**: http://localhost:5000/health
- **API Endpoint**: http://localhost:5000/api
- **Environment**: Development mode by default

### React Frontend
- **Port**: 3000
- **URL**: http://localhost:3000
- **Hot Reload**: Enabled in development mode
- **API Proxy**: Configured to proxy requests to backend

## Development Workflow

### Start Services
```bash
docker-compose up
```

### Start in Background
```bash
docker-compose up -d
```

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f mongodb
```

### Stop Services
```bash
docker-compose down
```

### Stop and Remove Volumes
```bash
docker-compose down -v
```

### Rebuild Services
```bash
# Rebuild all
docker-compose build

# Rebuild specific service
docker-compose build backend
docker-compose build frontend

# Rebuild and start
docker-compose up --build
```

## Environment Variables

Create a `.env` file in the root directory with the following variables:

```env
# MongoDB
MONGO_ROOT_USERNAME=admin
MONGO_ROOT_PASSWORD=your-secure-password
MONGO_DATABASE=weddingtemplates

# Flask Backend
FLASK_ENV=development
FLASK_DEBUG=1
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret-key

# Frontend
REACT_APP_API_URL=http://localhost:5000/api
REACT_APP_ENV=development
```

## Accessing Services

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:5000/api
- **Backend Health**: http://localhost:5000/health
- **MongoDB**: mongodb://localhost:27017

## MongoDB Connection (from host)

To connect to MongoDB from your host machine:

```bash
mongosh "mongodb://admin:password123@localhost:27017/weddingtemplates?authSource=admin"
```

Or using MongoDB Compass:
```
mongodb://admin:password123@localhost:27017/weddingtemplates?authSource=admin
```

## Development Tips

1. **Hot Reload**: Both frontend and backend support hot reload in development mode
2. **Volume Mounts**: Source code is mounted as volumes, so changes are reflected immediately
3. **Database Persistence**: MongoDB data persists in Docker volumes even after container restart
4. **Network**: All services are on the same Docker network (`weddingtemplates_network`)

## Troubleshooting

### Port Already in Use
If you get port conflict errors:
```bash
# Change ports in docker-compose.yml or stop the conflicting service
```

### MongoDB Connection Issues
```bash
# Check MongoDB health
docker-compose exec mongodb mongosh --eval "db.adminCommand('ping')"

# Check backend connection
docker-compose logs backend
```

### Frontend Not Loading
```bash
# Check if node_modules are installed
docker-compose exec frontend npm install

# Rebuild frontend
docker-compose build frontend
```

### Permission Issues (Linux/Mac)
```bash
# Fix uploads directory permissions
docker-compose exec backend chmod -R 755 /app/uploads
```

## Production Deployment

For production, modify:
1. Set `FLASK_ENV=production` and `FLASK_DEBUG=0`
2. Use strong, random `SECRET_KEY` and `JWT_SECRET_KEY`
3. Change MongoDB credentials
4. Use proper CORS origins
5. Enable HTTPS
6. Use production-ready React build

## Cleaning Up

```bash
# Stop and remove containers
docker-compose down

# Stop, remove containers and volumes
docker-compose down -v

# Remove images
docker-compose down --rmi all
```

