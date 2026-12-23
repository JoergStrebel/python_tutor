"""Step 10 drills -- classes, __init__, methods, __repr__, dataclasses.

Unlike the earlier steps these drills ask you to write whole classes. Delete the
`raise NotImplementedError` lines and write the real bodies.
"""

# You will need this import for drill 5.
from dataclasses import dataclass
from math import sqrt

class Counter:
    """Drill 1: a counter that remembers its value.

        c = Counter()        # starts at 0
        c.value              -> 0
        c.increment()        -> 1     (and c.value becomes 1)
        c.increment(5)       -> 6
        c.reset()            -> 0
        Counter(10).value    -> 10    (an optional starting value)

    Practise: __init__ with a default argument, an attribute, and methods that
    change it. Each method returns the new value.
    """

    def __init__(self, start=0):
        self.value = start

    def increment(self, by=1):
        self.value += by
        return self.value

    def reset(self):
        self.value = 0
        return self.value


class Rectangle:
    """Drills 2 and 3: a rectangle that can measure itself and print nicely.

        r = Rectangle(3, 4)
        r.width          -> 3
        r.height         -> 4
        r.area()         -> 12
        r.perimeter()    -> 14
        repr(r)          -> "Rectangle(width=3, height=4)"

    Drill 2 is __init__, area and perimeter.
    Drill 3 is __repr__ -- note the exact format expected above.
    """

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * self.width + 2 * self.height

    def __repr__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


class BankAccount:
    """Drill 4: an account that refuses to go overdrawn.

        a = BankAccount("ada")        # balance defaults to 0
        a = BankAccount("ada", 100)
        a.owner            -> "ada"
        a.balance          -> 100
        a.deposit(50)      -> 150     (and a.balance becomes 150)
        a.withdraw(30)     -> 120
        a.withdraw(1000)   -> raises ValueError, and the balance is unchanged

    The error message must mention the amount requested.

    Practise: methods that change state, plus a `raise` guard from step 9.
    """

    def __init__(self, owner: str, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount :int):
        if amount >= 0:
            self.balance += amount
        return self.balance

    def withdraw(self, amount:int):
        if amount >= 0:
            if self.balance - amount <0:
                raise ValueError(f"insufficient funds for withdrawal of {amount}")
            self.balance -= amount
        return self.balance


# Drill 5: rewrite this as a dataclass.
#
#     p = Point(3, 4)
#     p.x               -> 3
#     repr(p)           -> "Point(x=3, y=4)"
#     Point(1, 2) == Point(1, 2)   -> True     (a plain class gives False here)
#     Point(0, 0).distance_to(Point(3, 4))  -> 5.0
#
# Add the @dataclass decorator and declare the two fields with type
# annotations, then write distance_to yourself. Do NOT write __init__ or
# __repr__ -- the decorator generates them.
#
# The distance formula is the square root of (dx squared + dy squared).
# math.sqrt or the ** 0.5 operator will both do it.
@dataclass
class Point:
    """Drill 5: a point, as a dataclass."""
    x: int
    y: int

    def distance_to(self, other: "Point") -> float :
        return sqrt((self.x - other.x) ** 2 + (self.y - other.y) ** 2)


class Stack:
    """Drill 6: a last-in, first-out stack wrapping a list.

        s = Stack()
        s.is_empty()   -> True
        s.push("a")
        s.push("b")
        len(s)         -> 2
        s.peek()       -> "b"      (look, do not remove)
        s.pop()        -> "b"      (remove and return)
        len(s)         -> 1
        s.is_empty()   -> False

    Popping or peeking an empty stack must raise an IndexError.

    Practise: wrapping a list in a class, and __len__ so that len() works.
    """

    def __init__(self):
        self.store = []

    def push(self, item) -> None:
        self.store.append(item)

    def pop(self):
        return self.store.pop()

    def peek(self):
        return self.store[-1]

    def is_empty(self) -> bool:
        return not bool(self.store)

    def __len__(self) -> int:
        return len(self.store)

    def __repr__(self) -> str:
        return f"Stack({self.store[0:2]})"

