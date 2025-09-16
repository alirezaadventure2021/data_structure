
s = set()

s.add(1)
s.add(2)
s.add(3)
s.add(4)

# Looking if item exist
if 1 in s:
    print(True)

# Remove from table
try:
    s.remove(1)
except:
    print("record does not exist")
    
string = "aaaaaadddddfffffaaaeeeeerrrrr"

sett = set(string)


# HashMap - Dictionary

d= {'greg':1 , "gre":2 , "rob":3}

d['ali'] = 4

if 'greg' in d:
    print(True)
    
    
for key, value in d.items():
    print(key , value)
    
print(d)

# 
from collections import defaultdict

default = defaultdict(str)

default[1]

print(default)

from collections import Counter

strin = "aaaasdfasdfasdfasdfasdfasdf"
counter = Counter(strin)

print(counter)