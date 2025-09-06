# Move.py

class Move:
    def __init__(self, x, y):
        self._x = x
        self._y = y

    def __str__(self):
        if self._x == -1 and self._y == -1:
            return "SWAP()"
        return f"Move({self._x}, {self._y})"

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y