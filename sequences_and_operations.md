|                           | tuple (immutable) | set            | dict                    | list        | string (immutable)|
|---------------------------|-------|----------------|-------------------------|-------------|--------|
| create                    | t=(x,y) | set(), {1,2,3} | {}, {"a":1,"b":2,"c":3} | [], [1,2,3] | s: str, s="abc" |
| append                    | tup1+=tup2 (rebinding!)      | set.add(), set.update()               | dict[key]=value                        | list.append(item)            | s += "text" (rebinding!)      |
| insert at position        | t[:i] + (value,) + t[i+1:]      | <n.a., sets are unordered>               | <n.a.>                        | list.insert(index, item)            | s[:i] + value + s[i+1:]       |
| delete at position        | t[:i] + t[i+1:]     | <n.a., sets are unordered>               | <n.a.>                        | del list[n], list.pop(n)   | s[:i] + s[i+1:]       |
| delete element            | <list comprehension>      | set.remove(item), set.discard(item)               | del dict[key]                        | list.remove(item)            | <n.a.>       |
| pop last element          | t[-1:]       | <n.a., sets are unordered>               | <n.a.>                        | list.pop()            | s[-1:]       |
| iterate over all elements |       |                |                         |             |        |
| get number of elements    |       |                |                         |             |        |
| read from position        |       |                |                         |             |        |
| check availability        |  N in t     |                |                         |             |  c in s      |