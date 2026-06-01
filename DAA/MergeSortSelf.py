array=[9,8,7,6,5,4,3,2]
def mergesort_divide(array):
    array_l=array[0:len(array)//2]
    array_r=array[len(array)//2:len(array)]
def mergesort_merge(array_l,array_r):
    i=0
    j=0
    k=0
    array_t=[]
    while i<len(array_l) and j<len(array_r):
        if(array_l[i]<array_r[j]):
            array_t[k]=array_l[i]
            k+=1
            i+=1
        else:
            array_t[k]=array_r[j]
            k+=1
            j+=1 
    while  i<len(array_l):
        
            array_t[k]=array_l[i]
            k+=1
            i+=1

    while  j<len(array_r):
        
            array_t[k]=array_r[j]
            k+=1
            j+=1 
            