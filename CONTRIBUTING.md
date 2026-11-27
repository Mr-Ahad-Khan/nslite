# Contributing to nslite

We welcome contributions to help school students learn computational mathematics.

## Development Setup

1. Fork and clone the repository.
2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate
   ```
3. Install dependencies in editable mode:
   ```bash
   pip install -e ".[dev]"
   ```
4. Run tests:
   ```bash
   pytest
   ```

## Guidelines

- All functions must take standard Python types (`list`, `int`, `float`) and return standard types.
- Validate inputs and raise clear `ValueError` exceptions with descriptive messages.
- Add unit tests for any new features in the `tests/` directory.
