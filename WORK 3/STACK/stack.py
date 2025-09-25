# Stack implementation using list
stack = []

# Push operations
stack.append("Open Notes")
stack.append("Open Quiz")
stack.append("Submit Quiz")

print("Stack after pushes:", stack)

# Pop two elements
stack.pop()   # removes "Submit Quiz"
stack.pop()   # removes "Open Quiz"

print("Stack after popping two:", stack)

# Which is left?
if stack:
    print("Element left on stack:", stack[-1])
else:
    print("Stack is empty")
# Stack for Topics
stack = []

# Push operations
stack.append("Topic1")
stack.append("Topic2")
stack.append("Topic3")

print("Stack after pushes:", stack)

# Undo last action (pop)
stack.pop()

print("Stack after undo (pop):", stack)

# Which remains on top?
if stack:
    print("Element on top now:", stack[-1])
else:
    print("Stack is empty")
# Stack operations challenge
stack = []

# Push operations
stack.append("X")
stack.append("Y")
stack.append("Z")

print("Stack after pushes:", stack)

# Pop twice
stack.pop()
stack.pop()

print("Stack after 2 pops:", stack)

# Top element now
if stack:
    print("Element on top now:", stack[-1])
else:
    print("Stack is empty")

print('''Start empty stack → push in order "X", "Y", "Z"

Push X → [X]

Push Y → [X, Y]

Push Z → [X, Y, Z] (Z is top)
Pop → removes Z → [X, Y]

Pop → removes Y → [X]

✅ Final stack = [X] (top = X)''')