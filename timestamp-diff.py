from datetime import datetime 

def solve():
    try:
        t = int(input())
    except EOFError:
        return
      
    fmt = '%a %d %b %Y %H:%M:%S %z'
    
    for _ in range(t):
        t1 = datetime.strptime(input(), fmt)
        t2 = datetime.strptime(input(), fmt)
        
        diff = int(abs((t1 - t2).total_seconds()))
        print(diff)

if __name__ == "__main__":
    solve()
