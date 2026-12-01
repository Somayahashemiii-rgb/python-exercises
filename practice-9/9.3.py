def isthiszero(num):
    if not isinstance(num, (int, float)):
        raise TypeError("The parameter must be a number")
    if num == 0:
        return True
    else:
        return False

values = [0, 5, 3.14, 0.0, "hello", None]

for v in values:
    try:
        print(v,  "-->", isthiszero(v))
    except TypeError as e:
        print(v, "--> TypeError:", e)