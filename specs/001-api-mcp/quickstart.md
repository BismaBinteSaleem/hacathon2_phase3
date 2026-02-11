# Quickstart Guide: Todo AI Chatbot

**Created**: 2026-02-10
**Purpose**: Get development environment running quickly

## Prerequisites

### System Requirements

- **Python**: 3.11 or higher
- **Operating System**: Linux, macOS, or Windows
- **Database**: Neon PostgreSQL (free tier available)
- **Tools**: Git, Python package manager (pip/uv)

### Required Accounts

1. **Neon PostgreSQL**: Create a free account at neon.tech
2. **OpenAI**: Get API keys for ChatGPT integration
3. **GitHub**: For version control (optional)

## Setup Steps

### 1. Clone the Repository

```bash
git clone [repository-url]
cd hacathon2/phase3 hacathon2
```

### 2. Create Virtual Environment

```bash
# Using uv (recommended)
uv init
uv sync

# Or using pip
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create `.env` file in the project root:

```env
# Database Configuration
DATABASE_URL="postgresql://username:password@hostname/database?pool_size=10"

# OpenAI Configuration
OPENAI_API_KEY="your-openai-api-key-here"

# Application Configuration
APP_HOST="0.0.0.0"
APP_PORT="8000"
APP_ENV="development"

# Auth Configuration
BETTER_AUTH_SECRET="your-secret-key-here"
```

### 4. Set Up Neon PostgreSQL

1. **Create Database**:
   - Log into Neon Console
   - Create new project
   - Note the connection string

2. **Update DATABASE_URL**:
   - Replace placeholder values in .env file
   - Use the Neon connection string format

3. **Test Connection**:
   ```bash
   python -c "from src.utils.database import get_db; print('Connection successful')"
   ```

### 5. Initialize Database

```bash
# Create initial migration
alembic revision --autogenerate -m "Initial schema"

# Apply migration
alembic upgrade head

# Verify tables created
python -c "from src.models import Base; print('Tables:', Base.metadata.tables.keys())"
```

### 6. Run Development Server

```bash
# Start backend server
python -m src.main

# Or using uv
uv run python -m src.main

# Server should start on http://localhost:8000
```

### 7. Test API Endpoints

```bash
# Test health check
curl http://localhost:8000/health

# Test API docs
open http://localhost:8000/docs
```

## Development Workflow

### Code Style

- Use **Black** for code formatting
- Use **isort** for import organization
- Use **mypy** for type checking
- Use **pytest** for testing

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/test_models.py
```

### Database Migrations

```bash
# After model changes
alembic revision --autogenerate -m "Description of changes"

# Apply migration
alembic upgrade head

# If needed, rollback
alembic downgrade -1
```

## Common Issues

### Database Connection Issues

**Problem**: Connection refused
**Solution**:
- Check Neon database is running
- Verify DATABASE_URL is correct
- Check network connectivity

**Problem**: Authentication failed
**Solution**:
- Check Neon user credentials
- Verify database permissions
- Check .env file for typos

### Python Environment Issues

**Problem**: Module not found
**Solution**:
- Activate virtual environment
- Run `uv sync` or `pip install -r requirements.txt`
- Check Python version compatibility

**Problem**: Import errors
**Solution**:
- Check file paths and imports
- Verify Python path settings
- Restart development server

### Testing Issues

**Problem**: Tests fail due to database
**Solution**:
- Ensure test database is set up
- Check test configuration
- Verify test data fixtures

## Production Deployment

### Environment Configuration

Create separate `.env.production` with production settings:

```env
# Production settings
DATABASE_URL="postgresql://..."
OPENAI_API_KEY="..."
APP_ENV="production"
UV_THREAD_POOL_SIZE="20"
```

### Deployment Steps

1. **Build Application**:
   ```bash
   # Create requirements.txt
   uv pip freeze > requirements.txt
   ```

2. **Deploy to Server**:
   - Upload code to server
   - Install dependencies
   - Configure environment variables

3. **Run Database Migrations**:
   ```bash
alembic upgrade head
   ```

4. **Start Application**:
   ```bash
   # Using gunicorn
   gunicorn -w 4 -k uvicorn.workers.UvicornWorker src.main:app
   ```

## API Documentation

### Available Endpoints

- **GET** `/health` - Health check
- **POST** `/api/chat` - Chat endpoint
- **GET** `/api/tasks` - List tasks
- **POST** `/api/tasks` - Create task
- **PUT** `/api/tasks/{id}` - Update task
- **DELETE** `/api/tasks/{id}` - Delete task

### OpenAPI Documentation

Access API documentation at:
- **Development**: http://localhost:8000/docs
- **Production**: https://your-domain.com/docs

## Monitoring and Logging

### Application Logs

```bash
# Check application logs
tail -f logs/app.log

# Check error logs
tail -f logs/error.log
```

### Database Monitoring

- Use Neon console for database metrics
- Monitor connection pool usage
- Check query performance
- Set up alerts for database issues

## Troubleshooting

### Debug Mode

Enable debug mode in .env:

```env
APP_DEBUG=true
```

### Verbose Logging

```bash
# Enable detailed logging
export LOG_LEVEL=DEBUG

# Run with verbose output
python -m src.main --verbose
```

### Common Debug Commands

```bash
# Check database connection
python -c "from src.utils.database import get_db; print('DB OK')"

# Test API endpoint
curl -X POST http://localhost:8000/api/chat -H "Content-Type: application/json" -d '{"message": "test"}'

# Check migrations
alembic history
```

## Next Steps

After completing this quickstart:

1. **Implement MCP Tools**: Follow Phase 2 implementation
2. **Configure OpenAI Agent**: Follow Phase 4 configuration
3. **Test Integration**: Test end-to-end functionality
4. **Deploy**: Follow production deployment guide
5. **Monitor**: Set up monitoring and alerting

## Support

For issues and questions:

1. **Check documentation**: Review this guide
2. **Check logs**: Look for error messages
3. **Search issues**: Check GitHub issues
4. **Ask for help**: Open a new issue with details

## Contributing

1. **Fork repository**
2. **Create feature branch**
3. **Make changes**
4. **Add tests**
5. **Submit pull request**

## License

This project is licensed under the MIT License - see the LICENSE file for details.