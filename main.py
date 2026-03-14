def natural_num(n):
    if n==30:
        print("End")
        return
    print(n)
    natural_num(n+1)
print(natural_num(1))