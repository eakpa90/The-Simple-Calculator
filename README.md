# The-Simple-Calculator
#  the-simple-caculator — Terminal Calculator

A small terminal calculator built with Python's standard library only.

## Requirements

- Python 3.8 or newer
# the-simple-calculator — Terminal Calculator

A small terminal calculator built with Python's standard library only.

## Requirements

- Python 3.8 or newer
- No third-party packages

## Run it

From this directory, run:

```bash
python3 calculator.py
```

## Commands

| Command | Meaning | Example |
|---|---|---|
| `add <a> <b>` | Add two numbers | `add 10 4` |
| `sub <a> <b>` | Subtract the second number from the first | `sub 10 4` |
| `mul <a> <b>` | Multiply two numbers | `mul 3 7` |
| `div <a> <b>` | Divide the first number by the second | `div 10 4` |
| `help` | Show supported commands | `help` |
| `quit` | Exit the program | `quit` |

Negative numbers and decimal numbers are supported.

## Example session

```text
Terminal Calculator — type 'help' for commands, 'quit' to exit.
> add 10 4
✦ Result: 14
> mul 3 7
✦ Result: 21
> add -10 -5
✦ Result: -15
> div 5 0
Error: Cannot divide by zero.
> quit
Goodbye! Thanks for using the calculator.
```

## Design notes

- **Separate responsibilities:** `main()` handles the input loop, `process_command()` validates commands, and `calculate()` performs arithmetic.
- **Data-driven operations:** a dictionary maps each command to a function from Python's `operator` module, avoiding a long `if/elif` chain.
- **Validate before calculating:** command names, argument counts, and numeric values are checked before the operation runs.
- **Handle expected failures:** invalid numbers, division by zero, Ctrl+C, and end-of-input are handled without a traceback.
- **No `eval()`:** the program accepts only the four explicitly supported operations, rather than executing arbitrary Python expressions.

## Quick manual test checklist

- [ ] `add 10 4` → `14`
- [ ] `sub 10 4` → `6`
- [ ] `mul 3 7` → `21`
- [ ] `div 10 2` → `5`
- [ ] `add -10 -5` → `-15`
- [ ] `div 10 0` → clear error, program continues
- [ ] `add cat dog` → clear error, program continues
- [ ] `add 5` and `mul 1 2 3` → usage error, program continues
- [ ] `something` → suggests `help`
- [ ] `help` → lists commands
- [ ] `quit` → exits cleanly

## GitHub submission

This folder is ready to initialize as a Git repository and push to a GitHub repository named `the-simple-calculator`.

```bash
git init
git add calculator.py README.md
git commit -m "Build robust terminal calculator"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/the-simple-calculator.git
git push -u origin main
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username. Create the empty repository on GitHub first. Do not include a GitHub token or password in your source code.
```bash
python3 calculator.py
```

## Commands


| Command | Meaning | Example |
|---|---|---|
| `add <a> <b>` | Add two numbers | `add 10 4` |
| `sub <a> <b>` | Subtract the second number from the first | `sub 10 4` |
| `mul <a> <b>` | Multiply two numbers | `mul 3 7` |
| `div <a> <b>` | Divide the first number by the second | `div 10 4` |
| `help` | Show supported commands | `help` |
| `quit` | Exit the program | `quit` |

Negative numbers and decimal numbers are supported.

## Example session

```text
Terminal Calculator — type 'help' for commands, 'quit' to exit.
> add 10 4
✦ Result: 14
> mul 3 7
✦ Result: 21
> add -10 -5
✦ Result: -15
> div 5 0
Error: Cannot divide by zero.
> quit
Goodbye! Thanks for using the calculator.
```

## Design notes

- **Separate responsibilities:** `main()` handles the input loop, `process_command()` validates commands, and `calculate()` performs arithmetic.
- **Data-driven operations:** a dictionary maps each command to a function from Python's `operator` module, avoiding a long `if/elif` chain.
- **Validate before calculating:** command names, argument counts, and numeric values are checked before the operation runs.
- **Handle expected failures:** invalid numbers, division by zero, Ctrl+C, and end-of-input are handled without a traceback.
- **No `eval()`:** the program accepts only the four explicitly supported operations, rather than executing arbitrary Python expressions.

## Quick manual test checklist

- [ ] `add 10 4` → `14`
- [ ] `sub 10 4` → `6`
- [ ] `mul 3 7` → `21`
- [ ] `div 10 2` → `5`
- [ ] `add -10 -5` → `-15`
- [ ] `div 10 0` → clear error, program continues
- [ ] `add cat dog` → clear error, program continues
- [ ] `add 5` and `mul 1 2 3` → usage error, program continues
- [ ] `something` → suggests `help`
- [ ] `help` → lists commands
- [ ] `quit` → exits cleanly

## GitHub submission

This folder is ready to initialize as a Git repository and push to a GitHub repository named `the-simple-calculator`.

```bash
git init
git add calculator.py README.md
git commit -m "Build robust terminal calculator"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/the-simple-calculator.git
git push -u origin main
```

Replace `YOUR_GITHUB_USERNAME` with your GitHub username. Create the empty repository on GitHub first. Do not include a GitHub token or password in your source code.

