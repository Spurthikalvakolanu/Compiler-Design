# FIRST & FOLLOW (Final Version)

grammar = {}
FIRST = {}
FOLLOW = {}

def greet():
    print("Hello World")

greet()

# Input
n = int(input("Enter number of productions: "))
for _ in range(n):
    prod = input().replace(" ", "")
    lhs, rhs = prod.split("->")
    grammar[lhs] = rhs.split("|")

start = list(grammar.keys())[0]


# FIRST function
def first(symbol):
    if not symbol.isupper():
        return {symbol}

    if symbol in FIRST:
        return FIRST[symbol]

    result = set()

    for prod in grammar[symbol]:
        if prod == 'ε':
            result.add('ε')
        else:
            for ch in prod:
                temp = first(ch)
                result |= (temp - {'ε'})
                if 'ε' not in temp:
                    break
            else:
                result.add('ε')

    FIRST[symbol] = result
    return result


# FOLLOW function (fixed)
def follow(symbol, visited=None):
    if visited is None:
        visited = set()

    if symbol in visited:
        return set()

    visited.add(symbol)

    if symbol in FOLLOW:
        return FOLLOW[symbol]

    result = set()

    if symbol == start:
        result.add('$')

    for lhs in grammar:
        for prod in grammar[lhs]:
            for i in range(len(prod)):
                if prod[i] == symbol:

                    # A → αBβ
                    if i + 1 < len(prod):
                        nxt = prod[i + 1]
                        temp = first(nxt)

                        result |= (temp - {'ε'})

                        if 'ε' in temp:
                            result |= follow(lhs, visited)

                    # A → αB
                    else:
                        if lhs != symbol:
                            result |= follow(lhs, visited)

    FOLLOW[symbol] = result
    return result


# Compute FIRST
for nt in grammar:
    first(nt)

# Compute FOLLOW
for nt in grammar:
    follow(nt)


# Output
print("\nFIRST:")
for nt in grammar:
    print(nt, ":", FIRST[nt])

print("\nFOLLOW:")
for nt in grammar:
    print(nt, ":", FOLLOW[nt])