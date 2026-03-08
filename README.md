# Calculator Project

A simple Python calculator application. Includes basic operations and unit tests.

## Getting Started

1. Ensure you have Python 3.8+ installed.
2. Install dependencies (none required; uses only standard library). Tkinter is optional (included with standard Python on Windows/macOS) and only required if you want the GUI.
3. Run `python app.py` to start the **command-line interface**. Use `--help` for usage details, or append `--web` to launch the web interface.

   Examples:
   ```bash
   python app.py add 2 3      # prints 5
   python app.py              # starts interactive prompt
   python app.py --web        # start the Flask web server
   ```

4. For a richer HTML/JavaScript frontend, install Flask (`pip install -r requirements.txt`) and run the web server:
   ```bash
   python app.py
   ```
   then open http://127.0.0.1:5000/ in a browser to interact with the calculator.

## Structure

- `calculator.py` - core calculator logic and optional Tkinter GUI
- `tests/test_calculator.py` - unit tests using `unittest`
