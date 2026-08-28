def dispaly(n):
    if n==0:
        return
    print(n)
    dispaly(n-1)
dispaly(7)