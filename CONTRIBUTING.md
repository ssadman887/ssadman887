# Contributing to Map Scraper

Thank you for your interest in contributing to Map Scraper! This document provides guidelines and instructions for contributing.

## Code of Conduct

We are committed to providing a welcoming and inclusive environment. Please be respectful and constructive in all interactions.

## How to Contribute

### Reporting Bugs

Before creating bug reports, please check the issue list as you might find out that you don't need to create one. When you are creating a bug report, please include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps which reproduce the problem**
- **Provide specific examples to demonstrate the steps**
- **Describe the behavior you observed after following the steps**
- **Explain which behavior you expected to see instead and why**
- **Include screenshots if relevant**
- **Include your environment details** (OS, Python version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

- **Use a clear and descriptive title**
- **Provide a step-by-step description of the suggested enhancement**
- **Provide specific examples to demonstrate the steps**
- **Describe the current behavior and the expected behavior**
- **Explain why this enhancement would be useful**

### Pull Requests

- Follow the [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guide
- Use type hints where possible
- Add tests for new functionality
- Update documentation as needed
- Use clear commit messages
- Reference related issues

## Development Setup

```bash
# Clone the repository
git clone https://github.com/your-org/map-scraper.git
cd map-scraper

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"

# Install pre-commit hooks (optional)
pip install pre-commit
pre-commit install
```

## Running Tests

```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=map_scraper

# Run specific test file
pytest tests/test_models.py

# Run with verbose output
pytest -v
```

## Code Quality

### Linting

```bash
# Lint with flake8
flake8 map_scraper/

# Format with black
black map_scraper/

# Sort imports with isort
isort map_scraper/
```

### Type Checking

```bash
# Run mypy
mypy map_scraper/
```

## Commit Messages

Please use clear and descriptive commit messages:

```
feat: Add new feature
fix: Fix bug description
docs: Update documentation
style: Format code
test: Add tests
refactor: Refactor code
perf: Improve performance
```

Example:
```
feat: Add support for Bing Maps API

- Implement BingMapsScraper class
- Add Bing Maps API key configuration
- Add unit tests for Bing Maps scraper
```

## Documentation

- Use clear, simple language
- Include examples where helpful
- Update README.md for user-facing changes
- Add docstrings to functions and classes
- Use type hints for function signatures

## Areas for Contribution

We're looking for help with:

- [ ] Additional map source support (Bing Maps, Apple Maps)
- [ ] Async/concurrent scraping
- [ ] Advanced email extraction techniques
- [ ] Web UI for easier usage
- [ ] Database backend for storing results
- [ ] Machine learning for data validation
- [ ] Proxy support for large-scale scraping
- [ ] Integration with data enrichment APIs
- [ ] Better error handling and reporting
- [ ] Performance optimizations
- [ ] Documentation improvements
- [ ] Example scripts

## License

By contributing to Map Scraper, you agree that your contributions will be licensed under its MIT License.

## Questions?

Feel free to open an issue or contact the maintainers for questions or clarifications.

Thank you for contributing! 🎉
