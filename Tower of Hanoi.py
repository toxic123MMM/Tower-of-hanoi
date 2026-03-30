#program to move n disks in tower of henoi
def hanoi(n,a,b,c):
    if n == 1: 
        print("Move disk 1 from rod",a,"to rod",b)
        return
    #Move n-1 disk from a to b
    hanoi(n-1,a,b,c)
    print("Move disk",n,"from rod",a,"to rod",b)
    hanoi(n-1,c,b,a)
n = 4
hanoi(n,'A','C','B')

