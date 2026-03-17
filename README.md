# Modern Scientific Calculator (Python & CustomTkinter)

A fully functional, elegantly designed scientific calculator built in Python using the `customtkinter` library. This project features a sleek, responsive dark-mode UI with smooth micro-animations on hover/click and robust mathematical evaluation capabilities.

## Features

- **Premium UI**: Uses advanced CustomTkinter styling with rounded corner buttons and a seamless dark aesthetic.
- **Basic Math**: Standard operations (`+`, `-`, `*`, `/`) with visual clarity.
- **Scientific Operations**: Advanced math including trigonometric functions (sin, cos, tan, asin, acos, atan), logarithmic functions (ln, log), and square roots (√).
- **Constants**: Quickly input Pi (π) and Euler's number (e).
- **Safe Evaluation**: Relies on a securely mapped namespace rather than direct arbitrary code execution, shielding against standard eval() pitfalls.
- **Error Handling**: Gracefully handles mathematical edge cases like Division By Zero or erroneous input.
- **Backspace & Clear**: Easy correction mechanics for rapid calculations.

## Prerequisites

To run this calculator, you will need Python 3 installed along with a few dependencies.

## Installation

1. **Clone the repository** (if you haven't already):
   ```bash
   git clone https://github.com/pandey009/scientific-calculator-python.git
   cd scientific-calculator-python
   ```

2. **Install the required packages**:
   It is recommended to run this within a virtual environment.
   ```bash
   pip install -r requirements.txt
   ```
   > Note: The main requirement is `customtkinter>=5.2.2`.

## Usage

To launch the calculator, simply execute the main python script from your terminal:

```bash
python3 calculator.py
```

### Headless Testing

If you want to verify the logic module separately without loading the GUI, you can run the test script:

```bash
python3 test_logic.py
```

It will execute a series of unit tests and confirm if the math evaluations are securely processing as expected.

## License
MIT License
