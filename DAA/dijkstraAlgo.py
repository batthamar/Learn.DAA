import matplotlib.pyplot as plot
import networkx as nx
import numpy as np
Graph={'A':[['B',10],['C',20],['D',30]],
       'B':[['A',10],['E',15],['F',5]],
       'C':[['A',20],['E',8],['F',10],['G',10]],
       'D':[['A',30],['E',9],['G',1]],
       'E':[['B',15],['C',8],['D',9],['H',5]],
       'F':[['B',5],['C',10],['H',3]],
       'G':[['C',10],['D',1],['H',2]],
       'H':[['E',5],['F',3],['G',2]]
       }

G=nx.Graph()

# for node in Graph:
#     for neighbor, weight in Graph[node]:
#         G.add_edge(node,neighbor,weight=weight)
# pos=nx.spring_layout(G)
# nx.draw(G,pos,node_size=2000,node_color='blue',font_size=10,with_labels=True)
# edge_lables=nx.get_edge_attributes(G,'weight')
# nx.draw_networkx_edge_labels(G,pos,edge_labels=edge_lables)
# plot.show()

min_distance=[0]
for i in range(1,8):
    min_distance.append(np.inf)
j=0
for node  in Graph:
    for i in  Graph[node]:
       if min_distance[ord(i[0])-65]>i[1]+min_distance[j]:
           min_distance[ord(i[0])-65]=i[1]+min_distance[j]
           if G.has_node(i[0]):
              G.remove_node(i[0])
           G.add_edge(node,i[0],weight=i[1])
    j+=1
    print(min_distance)
pos=nx.spring_layout(G)
nx.draw(G,pos,node_size=2000,node_color='blue',font_size=10,with_labels=True)
edge_lables=nx.get_edge_attributes(G,'weight')
nx.draw_networkx_edge_labels(G,pos,edge_labels=edge_lables)
plot.show()

             


