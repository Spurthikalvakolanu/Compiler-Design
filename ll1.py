grammar = {}
FIRST = {}
FOLLOW = {}

# Input
n = int(input("Enter number of productions: "))
for _ in range(n):
    prod = input().replace(" ", "")
    lhs, rhs = prod.split("->")
    grammar[lhs] = rhs.split("|")

start = list(grammar.keys())[0]


# FIRST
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


# FOLLOW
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

                    if i + 1 < len(prod):
                        nxt = prod[i + 1]
                        temp = first(nxt)

                        result |= (temp - {'ε'})

                        if 'ε' in temp:
                            result |= follow(lhs, visited)

                    else:
                        if lhs != symbol:
                            result |= follow(lhs, visited)

    FOLLOW[symbol] = result
    return result


# Compute FIRST & FOLLOW
for nt in grammar:
    first(nt)

for nt in grammar:
    follow(nt)


# PRINT
print("\nFIRST:")
for nt in grammar:
    print(nt, ":", FIRST[nt])

print("\nFOLLOW:")
for nt in grammar:
    print(nt, ":", FOLLOW[nt])


# 🔥 LL(1) CHECK
def is_ll1():
    for A in grammar:
        prods = grammar[A]

        for i in range(len(prods)):
            for j in range(i + 1, len(prods)):

                alpha = prods[i]
                beta = prods[j]

                # FIRST(alpha)
                first_alpha = set()
                for ch in alpha:
                    temp = first(ch)
                    first_alpha |= (temp - {'ε'})
                    if 'ε' not in temp:
                        break
                else:
                    first_alpha.add('ε')

                # FIRST(beta)
                first_beta = set()
                for ch in beta:
                    temp = first(ch)
                    first_beta |= (temp - {'ε'})
                    if 'ε' not in temp:
                        break
                else:
                    first_beta.add('ε')

                # Condition 1
                if first_alpha & first_beta:
                    return False

                # Condition 2 (epsilon case)
                if 'ε' in first_alpha:
                    if first_beta & FOLLOW[A]:
                        return False

                if 'ε' in first_beta:
                    if first_alpha & FOLLOW[A]:
                        return False

    return True


# RESULT
if is_ll1():
    print("\nGrammar is LL(1)")
else:
    print("\nGrammar is NOT LL(1)")