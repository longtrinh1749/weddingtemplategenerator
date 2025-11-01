# Quick Start Guide

Get your Wedding Templates application running in 5 minutes!

## Prerequisites
- Docker Desktop installed and running
- Git (optional)

## Steps

1. **Navigate to project directory**
   ```bash
   cd weddingtemplates
   ```

2. **Copy environment file** (optional - uses defaults if skipped)
   ```bash
   cp env.example .env
   ```

3. **Start all services**
   ```bash
   docker-compose up --build
   ```

   This will:
   - Build MongoDB container
   - Build Flask backend container
   - Build React frontend container
   - Start all services

4. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:5000/api
   - Health Check: http://localhost:5000/health

## What's Running?

- **MongoDB**: Database on port 27017
- **Flask Backend**: API server on port 5000
- **React Frontend**: Web app on port 3000

## Common Commands

```bash
# Start in background
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild after code changes
docker-compose up --build
```

## Troubleshooting

**Port already in use?**
- Change ports in `docker-compose.yml`
- Or stop conflicting services

**Services not starting?**
- Check Docker Desktop is running
- Check logs: `docker-compose logs`
- Ensure ports 3000, 5000, 27017 are available

## Next Steps

- Check `README-DOCKER.md` for detailed documentation
- Start building your features in `backend/` and `frontend/`
- MongoDB connection string is automatically configured

Happy coding! 🎉

