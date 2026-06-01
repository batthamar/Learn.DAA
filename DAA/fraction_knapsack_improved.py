w=[10,20,30,40,50]
p=[20,30,40,50,60]
three_D_list=[]
weight=70
pwratio=[]
for i in range(0,len(w)):
    pwratio.append(p[i]/w[i])
for i in range(0,len(w)):
    three_D_list.append([pwratio[i],p[i],w[i]])
new_a=sorted(three_D_list)
max_profit=0
w_temp=new_a[-1][2]
i=-1
while weight!=0:
    while w_temp!=0:
        max_profit+=new_a[i][0]
        w_temp-=1
        weight-=1
        if weight==0:
            break
    i-=1
    w_temp=new_a[i][2]
print(f"the maximum profit is :{round(max_profit*10)/10}")