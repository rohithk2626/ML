from collections import deque
G={"A":["B","C"],"B":["D","E"],"C":["F"],"D":[],"E":["F"],"F":[]}
def bfs(g,s,goal):
 q=deque([(s,[s])]); seen={s}
 while q:
  n,p=q.popleft()
  if n==goal:return p
  for v in g.get(n,[]):
   if v not in seen:seen.add(v);q.append((v,p+[v]))
 return None
print("BFS path:",bfs(G,"A","F"))
