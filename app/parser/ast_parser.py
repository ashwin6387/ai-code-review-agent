import ast


def parse_python_code(code: str):
    tree = ast.parse(code)

    functions = []
    classes = []
    imports = []

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):
            functions.append({
                "name": node.name,
                "line": node.lineno
            })

        elif isinstance(node, ast.ClassDef):
            classes.append({
                "name": node.name,
                "line": node.lineno
            })

        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            imports.append(node.lineno)

    return {
        "functions": functions,
        "classes": classes,
        "imports": imports
    }