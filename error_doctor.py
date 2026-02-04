#!/usr/bin/env python3
"""
AI Error Doctor - A simple CLI tool to explain and fix error messages
"""
import argparse
import re
import sys


class ErrorDoctor:
    def __init__(self):
        self.error_patterns = {
            r"ModuleNotFoundError: No module named '(.*?)'": {
                "type": "ModuleNotFoundError",
                "explanation": "Python cannot find the module '{}'.",
                "fix": "Install the module using: pip install {}"
            },
            r"FileNotFoundError.*'(.*?)'": {
                "type": "FileNotFoundError",
                "explanation": "The file '{}' does not exist.",
                "fix": "Check the file path and ensure the file exists, or create it if needed."
            },
            r"SyntaxError: invalid syntax": {
                "type": "SyntaxError",
                "explanation": "There is a syntax error in your code.",
                "fix": "Check for missing colons, parentheses, brackets, or quotes. Review the line number indicated in the error."
            },
            r"IndentationError": {
                "type": "IndentationError",
                "explanation": "Your code has incorrect indentation.",
                "fix": "Ensure consistent use of tabs or spaces (prefer 4 spaces). Check that blocks are properly indented."
            },
            r"KeyError: '(.*?)'": {
                "type": "KeyError",
                "explanation": "The key '{}' does not exist in the dictionary.",
                "fix": "Use .get() method or check if key exists before accessing: if '{}' in dict:"
            },
            r"AttributeError.*'(.*?)' object has no attribute '(.*?)'": {
                "type": "AttributeError",
                "explanation": "The {} object does not have an attribute or method called '{}'.",
                "fix": "Check the object type and available methods. Use dir(object) to see available attributes."
            },
            r"TypeError: unsupported operand type": {
                "type": "TypeError",
                "explanation": "You're trying to perform an operation on incompatible data types.",
                "fix": "Convert variables to compatible types before the operation (e.g., int(), str(), float())."
            },
            r"ImportError": {
                "type": "ImportError",
                "explanation": "Python cannot import the specified module or name.",
                "fix": "Verify the module is installed and the import statement is correct."
            },
            r"ValueError": {
                "type": "ValueError",
                "explanation": "A function received an argument of correct type but inappropriate value.",
                "fix": "Check the value being passed to the function and ensure it meets the expected criteria."
            },
            r"IndexError": {
                "type": "IndexError",
                "explanation": "You're trying to access an index that doesn't exist in the sequence.",
                "fix": "Check the length of your list/array and ensure the index is within valid range (0 to len-1)."
            },
            r"NameError: name '(.*?)' is not defined": {
                "type": "NameError",
                "explanation": "The variable or function '{}' has not been defined.",
                "fix": "Define the variable before using it, or check for typos in the name."
            },
            r"ZeroDivisionError": {
                "type": "ZeroDivisionError",
                "explanation": "You're attempting to divide by zero.",
                "fix": "Add a check to ensure the divisor is not zero before performing division."
            },
            r"ConnectionError|ConnectionRefusedError": {
                "type": "ConnectionError",
                "explanation": "Cannot establish a network connection.",
                "fix": "Check network connectivity, firewall settings, and ensure the server is running."
            },
            r"PermissionError": {
                "type": "PermissionError",
                "explanation": "You don't have permission to access this resource.",
                "fix": "Run with appropriate permissions, or check file/directory access rights."
            },
            r"npm ERR!.*ENOENT": {
                "type": "npm ENOENT Error",
                "explanation": "npm cannot find a required file or directory.",
                "fix": "Run 'npm install' to install dependencies, or check if package.json exists."
            },
            r"npm ERR!.*EACCES": {
                "type": "npm Permission Error",
                "explanation": "npm lacks permission to access a file or directory.",
                "fix": "Fix npm permissions or use a node version manager like nvm."
            },
            r"fatal: not a git repository": {
                "type": "Git Error",
                "explanation": "The current directory is not a git repository.",
                "fix": "Initialize a git repository with 'git init' or navigate to an existing repository."
            },
            r"error: pathspec '.*?' did not match any file": {
                "type": "Git Pathspec Error",
                "explanation": "Git cannot find the specified file or path.",
                "fix": "Check the file name and path. Use 'git status' to see available files."
            },
        }
    
    def diagnose(self, error_message):
        """Diagnose an error message and provide explanation and fix."""
        for pattern, info in self.error_patterns.items():
            match = re.search(pattern, error_message, re.IGNORECASE)
            if match:
                groups = match.groups() if match.groups() else []
                explanation = info["explanation"].format(*groups) if groups else info["explanation"]
                fix = info["fix"].format(*groups) if groups else info["fix"]
                
                return {
                    "type": info["type"],
                    "explanation": explanation,
                    "fix": fix,
                    "matched": True
                }
        
        return {
            "type": "Unknown Error",
            "explanation": "Unable to identify this specific error pattern.",
            "fix": "Try searching for the error message online, check the documentation, or share the full stack trace for more help.",
            "matched": False
        }
    
    def format_diagnosis(self, diagnosis):
        """Format the diagnosis for display."""
        output = []
        output.append("=" * 70)
        output.append("🔍 ERROR DIAGNOSIS")
        output.append("=" * 70)
        output.append(f"\n📋 Error Type: {diagnosis['type']}\n")
        output.append(f"💡 Explanation:\n   {diagnosis['explanation']}\n")
        output.append(f"🔧 Suggested Fix:\n   {diagnosis['fix']}\n")
        output.append("=" * 70)
        return "\n".join(output)


def main():
    parser = argparse.ArgumentParser(
        description="AI Error Doctor - Explain and fix error messages",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  error-doctor "ModuleNotFoundError: No module named 'requests'"
  error-doctor "FileNotFoundError: [Errno 2] No such file or directory: 'data.txt'"
  cat error.log | error-doctor
        """
    )
    
    parser.add_argument(
        "error_message",
        nargs="?",
        help="The error message to diagnose (if not provided, reads from stdin)"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Show additional debugging information"
    )
    
    args = parser.parse_args()
    
    # Get error message from argument or stdin
    if args.error_message:
        error_message = args.error_message
    else:
        if sys.stdin.isatty():
            parser.print_help()
            sys.exit(1)
        error_message = sys.stdin.read().strip()
    
    if not error_message:
        print("Error: No error message provided", file=sys.stderr)
        sys.exit(1)
    
    # Diagnose the error
    doctor = ErrorDoctor()
    diagnosis = doctor.diagnose(error_message)
    
    # Display results
    print(doctor.format_diagnosis(diagnosis))
    
    if args.verbose:
        print(f"\nMatched Pattern: {diagnosis['matched']}")
        print(f"Original Message: {error_message[:200]}...")


if __name__ == "__main__":
    main()
