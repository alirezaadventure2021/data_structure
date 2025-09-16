from collections import deque

q = deque()

q.append(1)
q.append(2)
q.append(3)
q.append(4)

pop_out = q.popleft()
print(pop_out)
print(q)


