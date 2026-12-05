fib = [1, 2]
while fib[-1] < 100000000000:
    fib.append(fib[-1] + fib[-2])

t = int(input())
for _ in range(t):
    n = int(input())

    remaining = n
    ans = ""

    for f in reversed(fib):
        if remaining >= f:
            ans += "1"
            remaining -= f

        elif ans != "":
            ans += "0"

            
    print(f"{n} = {ans} (fib)")

