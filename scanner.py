import re

# ----------- KEYWORDS -----------
KEYWORDS = {
    "int", "float", "double", "char", "if", "else",
    "while", "for", "return", "void", "string"
}

# ----------- TOKEN RULES -----------
token_specification = [
    ("PREPROCESSOR", r'\#include\s*[<"][^>"]+[>"]|\#[a-zA-Z_]+'),
    ("NUMBER", r'\d+(\.\d+)?'),
    ("IDENTIFIER", r'[A-Za-z_]\w*'),
    ("OPERATOR", r'==|!=|<=|>=|[+\-*/=<>]'),
    ("SPECIAL", r'[;,()\{\}\[\]]'),
    ("SKIP", r'[ \t\n]+'),
    ("MISMATCH", r'.')
]

# Combine regex patterns
token_regex = "|".join(f"(?P<{name}>{pattern})" for name, pattern in token_specification)

# ----------- TOKENIZER FUNCTION -----------
def tokenize(code):
    tokens = []

    for match in re.finditer(token_regex, code):
        token_type = match.lastgroup
        value = match.group()

        if token_type == "IDENTIFIER" and value in KEYWORDS:
            token_type = "KEYWORD"
        elif token_type == "SKIP" or token_type == "MISMATCH":
            continue

        tokens.append((token_type, value))

    return tokens


# ----------- MAIN PROGRAM -----------
if __name__ == "__main__":
    filename = input("Enter C file name: ")

    try:
        with open(filename, "r") as file:
            code = file.read()
    except FileNotFoundError:
        print("File not found!")
        exit()

    tokens = tokenize(code)

    # ----------- TABLE OUTPUT -----------
    print("\n" + "-" * 45)
    print(f"| {'TOKEN TYPE':<20} | {'VALUE':<15} |")
    print("-" * 45)

    for token_type, value in tokens:
        if token_type == "KEYWORD":
            display_type = "Keyword"
        elif token_type == "IDENTIFIER":
            display_type = "Identifier"
        elif token_type == "OPERATOR":
            display_type = "Operator"
        elif token_type == "PREPROCESSOR":
            display_type = "Preprocessor"
        elif token_type == "NUMBER":
            display_type = "Number"
        elif token_type == "SPECIAL":
            display_type = "Special Symbol"
        else:
            display_type = token_type

        print(f"| {display_type:<20} | {value:<15} |")

    print("-" * 45)
