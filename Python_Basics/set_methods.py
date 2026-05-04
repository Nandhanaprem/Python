s={23,12,5,90}

s.add("python")

print(s)
s.remove(12)
print(s)

print(s.pop())
print(s.discard(90))

print(s)

set1={12,56,2,4}
set2={12,56,4}

print(set1.union(set2))
print(set1.intersection(set2))

print(set2.difference(set1))
print(set2.issubset(set1))