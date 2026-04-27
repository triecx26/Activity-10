from __future__ import annotations

import ast
from collections import Counter
from dataclasses import dataclass
from textwrap import dedent


@dataclass(frozen=True)
class Example:
    title: str
    source: str


EXAMPLES = [
    Example(
        title="1. For Loop",
        source=dedent(
            """
            total = 0
            for value in range(1, 6):
                if value % 2 == 0:
                    total += value
            else:
                print("loop finished", total)
            """
        ).strip(),
    ),
    Example(
        title="2. Generator Function",
        source=dedent(
            """
            def running_total(items):
                total = 0
                for item in items:
                    total += item
                    yield total
            """
        ).strip(),
    ),
    Example(
        title="3. Complex Conditional Statement",
        source=dedent(
            """
            def classify(x, y, ready):
                if (x > 10 and y < 5) or (ready and not (x == y)):
                    return "accept"
                elif x in {1, 2, 3} and y is not None:
                    return "review"
                return "reject"
            """
        ).strip(),
    ),
    Example(
        title="4. Complex Arithmetic Operation",
        source=dedent(
            """
            result = ((a + b) * (c - d) ** 2) / (e // 2 + f % 3) - -g
            """
        ).strip(),
    ),
]


NODE_EXPLANATIONS = {
    "Module": "The root node for a full piece of parsed Python source.",
    "Assign": "A normal assignment using `=` such as `total = 0`.",
    "FunctionDef": "A function definition created by `def ...`.",
    "arguments": "The container that stores a function's parameter list.",
    "arg": "One individual function parameter such as `x` or `items`.",
    "For": "A `for` loop statement.",
    "If": "An `if` or `elif` branch.",
    "Return": "A `return` statement inside a function.",
    "Yield": "A `yield` expression, which marks the function as a generator.",
    "Expr": "A standalone expression statement such as `print(...)`.",
    "Call": "A function call such as `range(...)` or `print(...)`.",
    "BoolOp": "A boolean operation using `and` or `or`.",
    "Compare": "A comparison such as `x > 10` or `y is not None`.",
    "BinOp": "A binary operation such as `a + b` or `x % 2`.",
    "UnaryOp": "A unary operation such as `-g` or `not ready`.",
    "AugAssign": "An augmented assignment such as `total += value`.",
    "Set": "A set literal such as `{1, 2, 3}`.",
    "Name": "An identifier such as a variable or function name.",
    "Constant": "A literal constant such as a number, string, or `None`.",
}


def summarize_nodes(tree: ast.AST) -> str:
    counts = Counter(type(node).__name__ for node in ast.walk(tree))
    interesting_nodes = [
        "Module",
        "Assign",
        "FunctionDef",
        "arguments",
        "arg",
        "For",
        "If",
        "Return",
        "Yield",
        "Expr",
        "Call",
        "BoolOp",
        "Compare",
        "BinOp",
        "UnaryOp",
        "AugAssign",
        "Set",
        "Name",
        "Constant",
    ]
    return ", ".join(
        f"{node_name}={counts[node_name]}"
        for node_name in interesting_nodes
        if counts[node_name]
    )


def explain_nodes(tree: ast.AST) -> str:
    counts = Counter(type(node).__name__ for node in ast.walk(tree))
    lines = []

    for node_name, explanation in NODE_EXPLANATIONS.items():
        count = counts[node_name]
        if count:
            reason = f"appears {count} time" if count == 1 else f"appears {count} times"
            lines.append(f"- {node_name}: {explanation} It {reason} in this example.")

    return "\n".join(lines)


def transpile_round_trip(source: str) -> tuple[ast.AST, str]:
    tree = ast.parse(source)
    transpiled = ast.unparse(tree)
    return tree, transpiled


def print_section(title: str) -> None:
    print("=" * 88)
    print(title)
    print("=" * 88)


def analyze_example(example: Example) -> None:
    tree, transpiled = transpile_round_trip(example.source)

    print_section(example.title)
    print("Code:")
    print(example.source)
    print("\nAST:")
    print(ast.dump(tree, indent=4))
    print("\nNodes:")
    print(summarize_nodes(tree))
    print("\nNode Explanations:")
    print(explain_nodes(tree))
    print("\nTranspiled:")
    print(transpiled)
    print()


def main() -> None:
    for example in EXAMPLES:
        analyze_example(example)


if __name__ == "__main__":
    main()
