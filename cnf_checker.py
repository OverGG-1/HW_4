import re

LITERAL = "(?:not )?[a-zA-Z][a-zA-Z0-9_]*"
BODY = f"(?:square|{LITERAL}(?: or {LITERAL})*)"
CLAUSE = f"(?:{BODY}|[(]{BODY}[)])"
CNF = f"{CLAUSE}(?: and {CLAUSE})*"


def cut_literal(s):
    return not s.startswith("not "), s.removeprefix("not ")

def parse_clause(s):
    s = s.strip("()")
    if s == "square": return ()
    return tuple(map(cut_literal, s.split(" or ")))

def parse_cnf(s):
    if not re.fullmatch(CNF, s):
        raise ValueError("Invalid CNF")
    return list(map(parse_clause, s.split(" and ")))


def check_resolution(a, b, result):
    a, b = set(a), set(b)

    for sign, name in a:
        x = (sign, name)
        nx = (not sign, name)

        if nx in b and ((a - {x}) | (b - {nx}) == set(result)):
            return True

    return False


def main():
    clauses = parse_cnf(input())
    n = int(input())
    buf = []

    for num in range(n):
        i, j, text = input().split(maxsplit=2)
        i, j = int(i), int(j)
        result = parse_clause(text)

        valid = (
            1 <= i <= len(clauses)
            and 1 <= j <= len(clauses)
            and check_resolution(
                clauses[i - 1], clauses[j - 1], result
            )
        )

        buf.append(f"Clause {num + 1}: {valid}")

        if not valid:
            buf.append("Invalid proof")
            return buf

        clauses.append(result)

    if clauses[-1] == ():
        buf.append("UNSAT proved")
    else:
        buf.append("Empty clause not derived")
    return buf