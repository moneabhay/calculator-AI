from flask import Flask, request, jsonify, render_template

# core calculator logic previously in calculator.py

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b



def create_app():
    app = Flask(__name__)

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/calculate", methods=["POST"])
    def calculate():
        data = request.get_json(force=True)
        op = data.get("operation")
        a = data.get("a")
        b = data.get("b")
        try:
            a = float(a)
            b = float(b)
            if op == "add":
                res = add(a, b)
            elif op == "subtract":
                res = subtract(a, b)
            elif op == "multiply":
                res = multiply(a, b)
            elif op == "divide":
                res = divide(a, b)
            else:
                raise ValueError("Unknown operation")
            return jsonify(result=res)
        except Exception as e:
            return jsonify(error=str(e)), 400

    return app


def _launch_cli():
    """Command line interface for calculator operations."""
    import argparse
    parser = argparse.ArgumentParser(description="Simple calculator CLI")
    parser.add_argument("operation", nargs="?", choices=["add", "subtract", "multiply", "divide"],
                        help="operation to perform")
    parser.add_argument("a", nargs="?", type=float, help="first operand")
    parser.add_argument("b", nargs="?", type=float, help="second operand")
    parser.add_argument("--web", action="store_true", help="launch web interface")
    args = parser.parse_args()

    if args.web:
        application = create_app()
        application.run(debug=True)
        return

    def compute(op, x, y):
        if op == "add":
            return add(x, y)
        if op == "subtract":
            return subtract(x, y)
        if op == "multiply":
            return multiply(x, y)
        if op == "divide":
            return divide(x, y)
        raise ValueError(f"Unknown operation {op}")

    if args.operation and args.a is not None and args.b is not None:
        try:
            print(compute(args.operation, args.a, args.b))
        except Exception as e:
            print(f"Error: {e}")
        return

    # interactive loop
    print("Calculator CLI (type 'quit' to exit)")
    while True:
        try:
            line = input("operation a b> ").strip()
        except EOFError:
            break
        if not line or line.lower() in ("quit", "exit"):
            break
        parts = line.split()
        if len(parts) != 3:
            print("usage: <operation> <a> <b>")
            continue
        op, sa, sb = parts
        try:
            a = float(sa)
            b = float(sb)
            print(compute(op, a, b))
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    _launch_cli()
