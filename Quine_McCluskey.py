def unite(a, b):
    r = ""
    for i in range(len(a)):
        if a[i] != b[i]:
            if r: return ""
            r = a[:i] + '-' + a[i+1:]
    return r

def iterate(lst):
    n = len(lst)
    res = [set() for _ in range(n-1)]
    used = set()
    for i in range(n-1):
        for a in lst[i]:
            for b in lst[i+1]:
                r = unite(a,b)
                if r:
                    res[i].add(r)
                    used.add(a)
                    used.add(b)
    return res, set().union(*lst) - used

def prepare(lst, n):
    res = [set() for _ in range(n+1)]
    for x in lst:
        bx = bin(x)[2:].zfill(n)
        res[bx.count('1')].add(bx)
    return res


def Quine_McCluskey(lst, n):
    implicants = prepare(lst, n)
    res = set()
    while (any(implicants)):
        implicants, tmp = iterate(implicants)
        res.update(tmp)
    return res