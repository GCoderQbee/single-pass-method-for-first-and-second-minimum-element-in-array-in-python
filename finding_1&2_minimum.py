a=list(map(int,input().split()))
def ans(a):
    if len(a)<2:
        return
    first=second=float("inf")
    for i in range(len(a)):
        if first>a[i]:
            second=first
            first=a[i]
            
        elif first<a[i]<second :
            second=a[i]
    return (first , second)
print("first:",ans(a)[0])
print("second:",ans(a)[1])
