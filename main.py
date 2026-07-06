def parenthesis(s, l, r, p, n):
    if p == 2 * n:
        for sss in s:
            print(sss, end = "")
        print("\n")
        return 0
    if l > r:
        s[p] = "}"
        parenthesis(s, l, r + 1, p + 1, n)
    if l < n:
        s[p] = "{"
        parenthesis(s, l + 1, r, p + 1, n)

n = int(input("Enter the amount of parenthesis: "))
s = [""] * 2 * n
print("\n")
parenthesis(s, 0, 0, 0, n)