# Python AST Translation and Transpilation Demo

This project examines how Python code is constructed in the Abstract Syntax Tree (AST) using the `ast` module. The analysis focuses on four required constructs:

1. `for` loops
2. generator functions
3. complex conditional statements
4. complex arithmetic operations

The AST structure is evaluated using:

```python
ast.dump(ast.parse(source_code), indent=4)
```

The script also demonstrates a simple transpilation round trip using:

```python
ast.unparse(ast.parse(source_code))
```

To make the output easier to read, the script now also prints short explanations for the AST node names it finds. For example:

- `Module` is the root node returned by `ast.parse(...)` for a full source file.
- `Assign` appears for normal assignments such as `total = 0`.
- `For` appears for `for` loops.
- `Yield` appears when a function is a generator.

## How to Run

```powershell
python ast_transpilation.py
```

## 1. For Loop

### Example

```python
total = 0
for value in range(1, 6):
    if value % 2 == 0:
        total += value
else:
    print("loop finished", total)
```

### Evaluation

The source is translated into a `Module` node that contains an `Assign` node and a `For` node. The loop variable appears as `Name(..., ctx=Store())`, while the iterable is represented as a `Call` to `range`. The conditional inside the loop is stored in `For.body`, and the `else` clause is stored in `For.orelse`. This shows that Python keeps the full loop structure, including `else`, inside the AST.

## 2. Generator Function

### Example

```python
def running_total(items):
    total = 0
    for item in items:
        total += item
        yield total
```

### Evaluation

This code becomes a `FunctionDef` node with `arguments`, an `Assign`, a `For` loop, and a `Yield` expression. The `yield` keyword is represented explicitly in the AST, which is what marks the function as a generator. This makes generator behavior easy to detect during transpilation or static analysis.

## 3. Complex Conditional Statement

### Example

```python
def classify(x, y, ready):
    if (x > 10 and y < 5) or (ready and not (x == y)):
        return "accept"
    elif x in {1, 2, 3} and y is not None:
        return "review"
    return "reject"
```

### Evaluation

The condition is translated into nested `If`, `BoolOp`, `Compare`, and `UnaryOp` nodes. Logical operators such as `and`, `or`, and `not` are preserved structurally rather than as plain text. Each comparison, such as `x > 10` or `y is not None`, becomes its own `Compare` node. This shows that Python keeps complex logical expressions in a precise tree form that a transpiler can inspect and transform safely.

## 4. Complex Arithmetic Operation

### Example

```python
result = ((a + b) * (c - d) ** 2) / (e // 2 + f % 3) - -g
```

### Evaluation

This expression is converted into multiple nested `BinOp` nodes, plus a `UnaryOp` for `-g`. Each arithmetic operator has its own AST node type, including `Add`, `Sub`, `Mult`, `Div`, `Pow`, `FloorDiv`, and `Mod`. The tree structure preserves operator precedence and associativity, which is essential for correct transpilation.

## Overall Evaluation

Python first parses source code into an AST that captures the structure and meaning of the program. The AST removes formatting details and keeps the important semantic relationships between statements and expressions. Because of this, the AST is a strong intermediate representation for transpilation: a tool can parse the code, inspect or transform nodes, and generate equivalent source code afterward.

## Files

- `ast_transpilation.py` contains the working Python demo.
- `README.md` contains the summarized evaluation report.
