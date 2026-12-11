def fizzbuzz(n: int) -> str | int:
    """« fizz » si multiple de 3, « buzz » si multiple de 5, « fizz buzz » si des deux, sinon n."""
    # Le cas « des deux » doit être testé en premier : 15 est aussi multiple de 3.
    if n % 15 == 0:
        return "fizz buzz"
    if n % 3 == 0:
        return "fizz"
    if n % 5 == 0:
        return "buzz"
    return n
