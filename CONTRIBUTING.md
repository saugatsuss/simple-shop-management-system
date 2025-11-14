# Contributing

## Getting Started

1. Fork the repository
2. Clone your fork
3. Create a feature branch: `git checkout -b feature/your-feature`
4. Set up local environment (see DEVELOPMENT.md)

## Development Workflow

### Before Starting

```bash
# Update main branch
git checkout main
git pull origin main

# Create feature branch
git checkout -b feature/short-description
```

### Making Changes

1. Make your changes
2. Run tests
3. Commit with descriptive messages

```bash
git add .
git commit -m "feat: add product category filtering"
```

### Commit Message Format

```
type(scope): subject

body

footer
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style (no logic change)
- `refactor`: Code refactor
- `test`: Tests
- `chore`: Build/dependency updates

**Examples**:
```
feat(auth): implement two-cookie auth system
fix(products): resolve quantity update bug
docs: update API documentation
```

## Code Style

### Backend (Python)

```python
# Follow PEP 8
# Use type hints
def create_product(db: Session, product: ProductCreate) -> Product:
    pass

# Docstrings
def login(credentials: LoginRequest) -> TokenResponse:
    """
    Login and receive authentication tokens.
    
    Args:
        credentials: Email and password
        
    Returns:
        TokenResponse with access and refresh tokens
        
    Raises:
        HTTPException: If credentials invalid
    """
```

### Frontend (JavaScript/React)

```javascript
// Use const, avoid var
// ESLint configuration in place
// Functional components with hooks

export function ProductForm() {
  const [formData, setFormData] = useState({})
  
  return (
    <div>
      {/* JSX here */}
    </div>
  )
}
```

## Testing

### Backend
```bash
cd backend
pytest
```

### Frontend
```bash
cd frontend
npm test
```

## Pull Request Process

1. Update README.md with new features
2. Update DEVELOPMENT.md if setup changes
3. Ensure tests pass
4. Submit PR with clear description

**PR Template**:
```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
How to test these changes

## Checklist
- [ ] Tests pass
- [ ] Documentation updated
- [ ] No new warnings
```

## Reporting Bugs

Create an issue with:
1. Clear title
2. Description and steps to reproduce
3. Expected vs actual behavior
4. Screenshots if applicable
5. Environment (OS, Python/Node version, etc.)

**Example**:
```markdown
## Bug: Login fails for email with plus sign

### Steps to Reproduce
1. Register with email: test+1@example.com
2. Try to login
3. See error: "Invalid email"

### Expected
Should successfully login

### Actual
Gets validation error

### Environment
- OS: macOS
- Python 3.11
- Browser: Chrome 120
```

## Feature Requests

Describe:
1. Use case
2. Expected behavior
3. Benefit to users
4. Possible implementation

## Code Review Guidelines

When reviewing:
- Check code quality
- Verify tests pass
- Ensure documentation updated
- Look for security issues
- Test locally if possible

## Release Process

1. Update version in `package.json` and requirements
2. Update CHANGELOG
3. Create git tag: `git tag v1.0.0`
4. Push tag: `git push origin v1.0.0`
5. Create GitHub release with notes

## Documentation

### Keep Updated
- README.md: Installation, quick start
- DEVELOPMENT.md: Setup and troubleshooting
- ARCHITECTURE.md: Design decisions
- Code comments: Complex logic

### Add Examples
```python
# Good
def calculate_discount(price: float, discount: float) -> float:
    """
    Calculate final price after discount.
    
    Example:
        >>> calculate_discount(100, 10)
        90.0
    """
    return price * (1 - discount / 100)
```

## Questions?

- Check existing documentation
- Search closed issues
- Create new issue with `question` label
- Start discussion for design ideas

## Code of Conduct

- Be respectful
- No harassment or discrimination
- Constructive feedback only
- Help each other learn

Thank you for contributing! 🎉
