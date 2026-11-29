n = 126
t = n
s = 0

while t > 0:
    d = t % 10
    s = s + d
    t = t // 10

if n % s == 0:
    print(n, "is a Niven number")
else:
    print(n, "is not a Niven number")
  