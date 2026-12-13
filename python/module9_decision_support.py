"""Module 9: deterministic logistics decision support under uncertainty."""
def recommend(stock, forecast_demand, capacity, confidence, threshold=70):
    values=(stock,forecast_demand,capacity,confidence,threshold)
    if any(v<0 for v in values) or confidence>100 or threshold>100:
        raise ValueError("Quantities must be non-negative; confidence and threshold must be <=100")
    gap=max(0,forecast_demand-stock)
    proposal=min(gap,capacity)
    return {"gap":gap,"proposal":proposal,"status":"human review required" if confidence<threshold else "proposal for approval"}

if __name__=="__main__":
    print(recommend(30,70,25,82))
