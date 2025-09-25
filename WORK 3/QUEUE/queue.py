from collections import deque

# Queue of 6 citizens
queue = deque(["Citizen1", "Citizen2", "Citizen3", "Citizen4", "Citizen5", "Citizen6"])
print("Initial queue:", list(queue))

# Serve 2 citizens (dequeue twice)
queue.popleft()  # Citizen1 served
queue.popleft()  # Citizen2 served

print("Queue after serving 2:", list(queue))

# Who is next?
if queue:
    print("Next to be served:", queue[0])
from collections import deque

# Queue of 4 patients
queue = deque(["Patient1", "Patient2", "Patient3", "Patient4"])
print("Initial queue:", list(queue))

# Serve 1 patient (dequeue once)
queue.popleft()

print("Queue after serving 1:", list(queue))

# Who is front now?
if queue:
    print("Front patient now:", queue[0])
else:
    print("Queue is empty")

