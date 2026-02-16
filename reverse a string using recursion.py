def rev_string(s):
    if s=="":
       return s
    return rev_string(s[1:])+s[0]
print(rev_string("sai"))
