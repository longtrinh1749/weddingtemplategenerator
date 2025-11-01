# Contributing to Wedding Templates

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to the project.

## Getting Started

1. **Fork the repository**
2. **Clone your fork**:
   ```bash
   git clone https://github.com/your-username/weddingtemplates.git
   cd weddingtemplates
   ```

3. **Create a branch**:
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b fix/your-bug-fix
   ```

4. **Set up development environment**:
   ```bash
   # Copy environment file
   cp env.example .env
   
   # Start Docker services
   docker-compose up -d
   ```

## Development Workflow

### Making Changes

1. **Make your changes** in the appropriate directory:
   - Backend code: `backend/`
   - Frontend code: `frontend/`
   - Documentation: Root directory or `docs/`

2. **Test your changes**:
   ```bash
   # Check backend
   docker-compose logs backend
   
   # Check frontend
   docker-compose logs frontend
   
   # Run tests (when available)
   docker-compose exec backend pytest
   docker-compose exec frontend npm test
   ```

3. **Commit your changes**:
   ```bash
   git add .
   git commit -m "feat: add new feature description"
   ```

### Commit Message Guidelines

Follow the [Conventional Commits](https://www.conventionalcommits.org/) format:

- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, etc.)
- `refactor:` - Code refactoring
- `test:` - Adding or updating tests
- `chore:` - Maintenance tasks

Examples:
```
feat: add drag-and-drop template builder
fix: resolve MongoDB connection timeout issue
docs: update API documentation
style: format code with black
refactor: reorganize frontend components
```

### Code Style

#### Backend (Python)
- Follow PEP 8 style guide
- Use type hints where appropriate
- Maximum line length: 120 characters
- Format code with `black` and `isort`

#### Frontend (React/JavaScript)
- Follow ESLint rules
- Use functional components with hooks
- Use meaningful variable and function names
- Add PropTypes or TypeScript types

### Pull Request Process

1. **Update your branch**:
   ```bash
   git checkout main
   git pull upstream main
   git checkout your-branch
   git rebase main
   ```

2. **Push your changes**:
   ```bash
   git push origin your-branch
   ```

3. **Create a Pull Request**:
   - Use a descriptive title
   - Provide a clear description of changes
   - Reference any related issues
   - Include screenshots if UI changes

4. **Wait for review**:
   - Address any feedback
   - Update PR if requested

## Project Structure

```
weddingtemplates/
├── backend/          # Flask API
├── frontend/         # React application
├── docs/             # Documentation
└── tests/            # Test files
```

## Testing

Before submitting a PR, ensure:
- [ ] All tests pass
- [ ] New features have tests
- [ ] Code is properly formatted
- [ ] No linting errors
- [ ] Documentation is updated

## Questions?

- Open an issue for bugs or feature requests
- Check existing issues and PRs
- Ask in discussions

Thank you for contributing! 🎉

