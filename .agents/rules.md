# Image Compressor Project Rules

- **Code Style**: Follow PEP 8 for Python code.
- **Dependency Management**: Always update `requirements.txt` if a new dependency is added.
- **Testing**: All new features must include unit tests in the `tests/` directory.
- **Error Handling**: Use descriptive error messages and handle common image-related exceptions (e.g., file not found, unsupported format).
- **Documentation**: Keep the `README.md` and agent workflows up to date with any changes.
- **Iterative Logic**: Ensure the iterative compression logic in `src/utils/compressor.py` remains efficient and respects the `max_iterations` limit.
