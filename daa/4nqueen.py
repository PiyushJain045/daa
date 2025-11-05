# 1) Define 6 parameter
n = int(input("Enter queens: "))

col = set()
posDiag = set()
negDiag = set()

res = []
board = [["."] * n for i in range(n)]

# 2) Main function
def backtrack(r):
    if r == n:
        copy = [" ".join(row) for row in board]
        res.append(copy)
        return res
    
    for c in range(n):
        if c in col or (r + c) in posDiag or (r - c) in negDiag:
            # print(f"{c}: r+c:{r+c}, r-c: {r-c}")
            continue

        col.add(c)
        posDiag.add(r + c)
        negDiag.add(r - c)
        board[r][c] = "Q"

        backtrack(r + 1)

        col.remove(c)
        posDiag.remove(r + c)
        negDiag.remove(r - c)
        board[r][c] = "."

# 3) Initiate
print(backtrack(0))

# 4) Print final Results
for sol in res:
    for r in sol:
        print(r)
    print("**********")