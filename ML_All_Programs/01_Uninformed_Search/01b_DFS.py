G={"A":["B","C"],"B":["D","E"],"C":["F"],"D":[],"E":["F"],"F":[]}
def dfs(g,s,goal):
 st=[(s,[s])];seen=set()
 while st:
  n,p=st.pop()
  if n==goal:return p
  if n not in seen:
   seen.add(n)
   for v in reversed(g.get(n,[])):
    if v not in seen:st.append((v,p+[v]))
 return None
print("DFS path:",dfs(G,"A","F"))
