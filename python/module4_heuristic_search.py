"""Module 4: A* search and hill climbing. Run: python module4_heuristic_search.py"""
from heapq import heappush, heappop

def astar(graph, start, goal, heuristic):
    frontier=[(heuristic.get(start,0),0,start,[start])]
    best={start:0}; expanded=[]
    while frontier:
        _,cost,node,path=heappop(frontier)
        if cost != best.get(node): continue
        expanded.append(node)
        if node==goal: return {"path":path,"cost":cost,"expanded":expanded}
        for nxt,weight in graph.get(node,[]):
            if weight<0: raise ValueError("A* requires non-negative edge costs")
            new=cost+weight
            if new<best.get(nxt,float("inf")):
                best[nxt]=new
                heappush(frontier,(new+heuristic.get(nxt,0),new,nxt,path+[nxt]))
    return {"path":None,"cost":None,"expanded":expanded}

def hill_climb(objective, start, step=.1, iterations=500):
    x,y=start
    for _ in range(iterations):
        candidates=[(x+dx,y+dy) for dx,dy in ((step,0),(-step,0),(0,step),(0,-step))]
        nx,ny=min(candidates,key=lambda p:objective(*p))
        if objective(nx,ny)>=objective(x,y): break
        x,y=nx,ny
    return (x,y),objective(x,y)

if __name__=="__main__":
    graph={"S":[("A",2),("B",1)],"A":[("G",8)],"B":[("C",2)],"C":[("G",3)],"G":[]}
    print(astar(graph,"S","G",{"S":4,"A":8,"B":3,"C":3,"G":0}))
    print(hill_climb(lambda x,y:x*x+y*y,(2.0,-1.0)))
