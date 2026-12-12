import heapq,itertools
G={"A":[("B",1),("C",4)],"B":[("D",2),("E",5)],"C":[("F",3)],"D":[("G",5)],"E":[("G",1)],"F":[("G",2)],"G":[]}
H={"A":7,"B":6,"C":4,"D":5,"E":1,"F":2,"G":0}
def search():
 c=itertools.count();q=[(H["A"],next(c),"A",["A"],0)];seen=set()
 while q:
  _,_,n,p,cost=heapq.heappop(q)
  if n=="G":return p,cost
  if n in seen:continue
  seen.add(n)
  for v,w in G[n]:
   if v not in seen:heapq.heappush(q,(H[v],next(c),v,p+[v],cost+w))
 return None,float("inf")
print("Greedy Best-First:",search())
