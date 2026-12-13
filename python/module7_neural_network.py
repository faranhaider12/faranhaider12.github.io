"""Module 7: a small sigmoid network trained on XOR using backpropagation."""
import math

def sigmoid(x):
    x=max(-30,min(30,x))
    return 1/(1+math.exp(-x))

def train_xor(learning_rate=.25, epochs=1200, hidden=4):
    if not 0 < learning_rate <= 1 or epochs < 1 or not 2 <= hidden <= 8:
        raise ValueError("Invalid learning rate, epoch count or hidden-unit count")
    data=[([0,0],0),([0,1],1),([1,0],1),([1,1],0)]
    w1=[[math.sin(j+1)*.6,math.cos(j+2)*.6] for j in range(hidden)]
    b1=[(j-hidden/2)*.08 for j in range(hidden)]
    w2=[math.sin(j+3)*.5 for j in range(hidden)]; b2=0.0
    loss=0.0
    for _ in range(epochs):
        loss=0.0
        for x,y in data:
            z=[sigmoid(w1[j][0]*x[0]+w1[j][1]*x[1]+b1[j]) for j in range(hidden)]
            out=sigmoid(sum(z[j]*w2[j] for j in range(hidden))+b2)
            loss-=y*math.log(out+1e-9)+(1-y)*math.log(1-out+1e-9)
            delta=out-y
            for j in range(hidden):
                dh=delta*w2[j]*z[j]*(1-z[j])
                w2[j]-=learning_rate*delta*z[j]
                w1[j][0]-=learning_rate*dh*x[0]
                w1[j][1]-=learning_rate*dh*x[1]
                b1[j]-=learning_rate*dh
            b2-=learning_rate*delta
    accuracy=sum((sigmoid(sum(sigmoid(w1[j][0]*x[0]+w1[j][1]*x[1]+b1[j])*w2[j] for j in range(hidden))+b2)>=.5)==bool(y) for x,y in data)
    return {"loss":loss/len(data),"accuracy":accuracy/4,"hidden":hidden}

if __name__=="__main__":
    print(train_xor())
