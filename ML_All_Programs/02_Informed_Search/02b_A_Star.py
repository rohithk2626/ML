import heapq,itertools
G={"A":[("B",1),("C",4)],"B":[("D",2),("E",5)],"C":[("F",3)],"D":[("G",5)],"E":[("G",1)],"F":[("G",2)],"G":[]}
H={"A":7,"B":6,"C":4,"D":5,"E":1,"F":2,"G":0}
def search():
 c=itertools.count();q=[(H["A"],next(c),0,"A",["A"])];best={"A":0}
 while q:
  _,_,cost,n,p=heapq.heappop(q)
  if cost!=best.get(n):continue
  if n=="G":return p,cost
  for v,w in G[n]:
   nc=cost+w
   if nc<best.get(v,float("inf")):
    best[v]=nc;heapq.heappush(q,(nc+H[v],next(c),nc,v,p+[v]))
 return None,float("inf")
print("A*:",search())
