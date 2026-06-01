import matplotlib.pyplot as plt
class knapsack:
    def __init__(self,profit,weight,w):
        self.profit=profit
        self.weight=weight
        self.w=w
    def sort_2_linked_array(self,arr1,arr2):
        a1=arr1[:]
        a2=arr2[:]
        temp1=[]
        temp2=[]
        while a1:
            for i in range(0,len(a1)):
                if (i==0):
                    index=i
                if (arr1[i]<a1[index]):
                    index=i
            temp1.append(a1[index])
            del a1[index]
            temp2.append(a2[index])
            del a2[index]
        return temp1 ,temp2
    def profit_max(self):
        A=self.sort_2_linked_array(self.profit,self.weight)
        P=A[0][::-1]
        W=A[1][::-1]
        profit=0
        w=0
        for i in range(0,len(P)):
            if(w+W[i]<=self.w):
                w+=W[i]
                profit+=P[i]
            else:
                profit+=(self.w-w)*(P[i]/W[i])
                return profit
    def weight_min(self):
        A=self.sort_2_linked_array(self.weight,self.profit)
       
        W=A[0]
        P=A[1]
        profit=0
        w=0
        for i in range(0,len(P)):
            if(w+W[i]<=self.w):
                profit+=P[i]
                w+=W[i]
            else:
                profit+=(self.w-w)*(P[i]/W[i])
                return profit
    def profit_per_weight_max(self):
        pperw=[self.profit[i]/self.weight[i] for i in range(0,len(self.profit))]
        A0=self.sort_2_linked_array(pperw,self.weight)
        A=self.sort_2_linked_array(pperw,self.profit)
        P=A[1][::-1]
        W=A0[1][::-1]
        
        profit=0
        w=0
        for i in range(0,len(P)):
            if(w+W[i]<=self.w):
                w+=W[i]
                profit+=P[i]
            else:
                profit+=(self.w-w)*(P[i]/W[i])
                return profit
p=[100,125,175,200,170,160,190]
w=[10,15,5,20,17,30,35]
weight=82
O=knapsack(p,w,weight)
values=[]
values.append(O.profit_max())
values.append(O.weight_min())
values.append(O.profit_per_weight_max())
title=['max_p','min_w','max_p/w']
plt.bar(title,values)
plt.ylabel("Total Profit earned")
# for i in range(len(values)):
#     plt.text(i, values[i], str(values[i]), ha='center', va='bottom')
for i in range (len(values)):
    plt.text(i,values[i],str(values[i]),ha='center',va='bottom')
plt.show()