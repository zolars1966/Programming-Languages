for _ in range(int(input())):
    n = int(input())

    p, q = map(int, input().split())
    
    res = "0."
    
    for _ in range(n):
        p *= 2
        
        if p >= q:
            res += "1"
            p -= q
        else:
            res += "0"
    
    print(res)
