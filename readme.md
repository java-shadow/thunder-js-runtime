# Thunder Hackathon 2.0 JavaScript Runtime

This is a Python submission for **Build Your Own JavaScript**.

The program accepts JavaScript code from a file, stdin, or a command-line
argument, executes it, and prints the JavaScript program output to stdout.

## Requirements

- Python 3
- One JavaScript engine installed and available in PATH:
  - Node.js, or
  - Deno, or
  - Bun, or
  - QuickJS

Node.js is recommended.

## How to Run

Clone the repository, then open a terminal in the project folder.

Run a JavaScript file:

```bash
python jsruntime.py samples/01_odd_even.js
```

Run JavaScript from stdin:

```bash
echo 'console.log("hello");' | python jsruntime.py
```

Run JavaScript directly from the command line:

```bash
python jsruntime.py --code 'console.log(2 + 3);'
```

Expected output:

```text
5
```

## Run the Test Cases

```bash
python run_tests.py
```

Expected output:

```text
PASS odd_even
PASS triangle
PASS armstrong
PASS array_reverse
PASS palindrome
5/5 tests passed
```

## Files

- `jsruntime.py` - main runtime program
- `run_tests.py` - test runner for the 5 visible hackathon test cases
- `samples/` - sample JavaScript programs

## How It Works

The submission language is Python. The Python program locates an installed
JavaScript engine, writes the input snippet to a temporary file, executes it,
and forwards stdout/stderr exactly.

This approach supports modern JavaScript features such as:

- `let` and `const`
- arrays and objects
- functions and arrow functions
- loops and conditionals
- callbacks
- spread/rest syntax
- common string and array methods
- `Math`
- `Date`
- type conversion and coercion

If your JavaScript engine is not named `node`, `deno`, `bun`, or `qjs`, set the
`JS_ENGINE` environment variable:

```bash
JS_ENGINE=/path/to/node python jsruntime.py program.js
```
