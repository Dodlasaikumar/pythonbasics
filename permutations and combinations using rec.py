def permutation(s, res="", l=[]):
    if len(s) == 0:
        l.append(res)
        return l
    for i in range(len(s)):
        ns = s[:i] + s[i+1:]
        ch = s[i]
        permutation(ns, res + ch, l)
    return l
print(permutation("abc"))


