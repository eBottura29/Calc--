import sys

variables = {}


def set_variable(name, value):
    variables[name] = value


def log_function(value):
    print(value)


def eval_expr(expr):
    return eval(expr, {}, variables)


def run_block(block_lines):
    """Run a block of code (list of lines)."""
    for line in block_lines:
        execute(line)


def collect_block(lines_iter):
    """Collect lines until matching '}'."""
    block = []
    for line in lines_iter:
        if line.strip() == "}":
            break
        block.append(line)
    return block


def execute(line, lines_iter=None):
    line = line.strip()
    if not line or line.startswith("//"):
        return

    # --- Handle if statement ---
    if line.startswith("if "):
        condition = line[3:].strip()
        if condition.endswith("{"):
            condition = condition[:-1].strip()
        block = collect_block(lines_iter)
        if eval_expr(condition):
            run_block(block)
        return

    # --- Handle normal commands ---
    parts = line.split(maxsplit=2)
    cmd = parts[0]

    if cmd == "log":
        # Join everything after 'log' so spaces are preserved
        expr = line[4:].strip()
        try:
            value = eval_expr(expr)
        except Exception:
            # If eval fails (like for strings), just print the literal
            value = expr.strip('"')
        log_function(value)

    elif cmd == "set":
        if len(parts) < 3:
            print("Usage: set <name> <expression>")
            return
        name, expr = parts[1], parts[2]
        value = eval_expr(expr)
        set_variable(name, value)


def interpreter(file_name):
    with open(file_name, "r") as f:
        lines_iter = iter(f.readlines())

        for line in lines_iter:
            execute(line, lines_iter)


def main():
    if len(sys.argv) > 1:
        file_name = sys.argv[1]
        interpreter(file_name)
    else:
        print("Please provide a .calc file to run")


if __name__ == "__main__":
    main()
