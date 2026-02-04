# AI Error Doctor 🩺

A simple Python CLI tool that takes error messages and provides clear explanations and fixes.

## Features

- 🔍 Analyzes common Python, npm, and git errors
- 💡 Provides clear explanations of what went wrong
- 🔧 Suggests practical fixes
- 📥 Supports both direct input and piped input from stdin

## Installation

1. Copy `error_doctor.py` to your desired location
2. Make it executable (Unix/Linux/Mac):
   ```bash
   chmod +x error_doctor.py
   ```

3. (Optional) Create an alias for easier use:
   ```bash
   # Add to your ~/.bashrc or ~/.zshrc
   alias error-doctor='python3 /path/to/error_doctor.py'
   ```

## Usage

### Direct input
```bash
python error_doctor.py "ModuleNotFoundError: No module named 'requests'"
```

### From file or command output
```bash
python error_doctor.py < error.log
cat error.log | python error_doctor.py
python my_script.py 2>&1 | python error_doctor.py
```

### Examples

```bash
# Python module error
python error_doctor.py "ModuleNotFoundError: No module named 'pandas'"

# File not found
python error_doctor.py "FileNotFoundError: [Errno 2] No such file or directory: 'data.txt'"

# Git error
python error_doctor.py "fatal: not a git repository"

# npm error
python error_doctor.py "npm ERR! code ENOENT"
```

## Supported Error Types

The tool currently recognizes and provides fixes for:

### Python Errors
- `ModuleNotFoundError`
- `FileNotFoundError`
- `SyntaxError`
- `IndentationError`
- `KeyError`
- `AttributeError`
- `TypeError`
- `ImportError`
- `ValueError`
- `IndexError`
- `NameError`
- `ZeroDivisionError`
- `ConnectionError`
- `PermissionError`

### npm Errors
- ENOENT errors
- EACCES permission errors

### Git Errors
- Not a git repository
- Pathspec errors

## Example Output

```
======================================================================
🔍 ERROR DIAGNOSIS
======================================================================

📋 Error Type: ModuleNotFoundError

💡 Explanation:
   Python cannot find the module 'requests'.

🔧 Suggested Fix:
   Install the module using: pip install requests

======================================================================
```

## Extending

To add new error patterns, edit the `error_patterns` dictionary in `error_doctor.py`:

```python
r"your_regex_pattern": {
    "type": "Error Type Name",
    "explanation": "What went wrong",
    "fix": "How to fix it"
}
```

## Requirements

- Python 3.6+
- No external dependencies

## Testing

Try these test commands:

```bash
# Test 1: Module error
python error_doctor.py "ModuleNotFoundError: No module named 'requests'"

# Test 2: Syntax error
python error_doctor.py "SyntaxError: invalid syntax"

# Test 3: Unknown error
python error_doctor.py "Some random error message"
```

## License

MIT License - feel free to use and modify as needed.

## Next Steps

To use this tool in your ai-error-doctor directory:
1. Copy error_doctor.py from this session folder to your project directory
2. Test it with various error messages
3. Add more error patterns as needed
4. Consider creating a setup.py for pip installation
