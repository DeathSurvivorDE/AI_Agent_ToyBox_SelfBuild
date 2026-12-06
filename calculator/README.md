# Calculator Application

This is a simple command-line calculator application that evaluates mathematical expressions with basic arithmetic operations.

## Architecture

The application follows a modular structure:

### Core Components

1. **Calculator Class** (`pkg/calculator.py`)
   - Implements expression evaluation using operator precedence
   - Supports basic operators: +, -, *, /
   - Uses infix notation with space-separated tokens
   - Handles operator precedence (multiplication/division before addition/subtraction)

2. **CLI Interface** (`main.py`)
   - Entry point for the application
   - Parses command-line arguments
   - Validates input expressions
   - Handles errors gracefully
   - Formats output as JSON

3. **Output Formatter** (`pkg/render.py`)
   - Converts calculation results to JSON format
   - Handles integer/float representation
   - Provides pretty-printed JSON output

### Operation Flow

1. User inputs expression via command line: `python main.py "3 + 5"`
2. Expression is parsed and tokenized
3. Calculator evaluates expression respecting operator precedence
4. Result is formatted as JSON and printed

## Usage

```bash
python main.py "expression"
```

Examples:
- `python main.py "3 + 5"` → `{"expression": "3 + 5", "result": 8}`
- `python main.py "2 * 3 - 8 / 2 + 5"` → `{"expression": "2 * 3 - 8 / 2 + 5", "result": 7}`

## Testing

Run unit tests with:
```bash
python -m unittest tests.py
```

The tests verify:
- Basic arithmetic operations
- Operator precedence
- Complex expressions
- Error handling for invalid inputs