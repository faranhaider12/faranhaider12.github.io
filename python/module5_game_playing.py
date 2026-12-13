"""Module 5: Minimax and alpha-beta pruning. Run: python module5_game_playing.py"""
def minimax(tree, maximizing=True, counts=None):
    counts = counts if counts is not None else {"visited":0}
    counts["visited"]+=1
    if isinstance(tree,(int,float)): return tree
    values=[minimax(child,not maximizing,counts) for child in tree]
    return (max if maximizing else min)(values)

def alpha_beta(tree, maximizing=True, alpha=float("-inf"), beta=float("inf"), counts=None):
    counts=counts if counts is not None else {"visited":0}
    counts["visited"]+=1
    if isinstance(tree,(int,float)): return tree
    value=float("-inf") if maximizing else float("inf")
    for child in tree:
        score=alpha_beta(child,not maximizing,alpha,beta,counts)
        if maximizing:
            value=max(value,score); alpha=max(alpha,value)
        else:
            value=min(value,score); beta=min(beta,value)
        if beta<=alpha: break
    return value

if __name__=="__main__":
    tree=[[3,5],[2,9],[0,1]]
    a={"visited":0}; b={"visited":0}
    print("Minimax:",minimax(tree,True,a),"nodes:",a["visited"])
    print("Alpha-beta:",alpha_beta(tree,True,counts=b),"nodes:",b["visited"])
