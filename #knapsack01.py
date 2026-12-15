def knapsack01(weight,prices,W):
    n=len(weight)
    items=[]
    for i in range(n):
        ratio=prices[i]/weight[i]
        items.append((ratio,weight[i],prices[i],i))
    items.sort(key=lambda x:x[0],reverse=True)
    total_profit=0
    selected_items=[]
    for ratio,wt,pr,idx in items:
        if(wt<W):
            selected_items.append(idx)
            total_profit+=pr
            W=W-wt
            print("total profit is :",total_profit)
            print("selected items are :",selected_items)
            return total_profit,selected_items

weight =[10,30,25,60,90,140]
prices =[60,30,100,250,180,520]
W=100
