def decimal(x):
    if x == 1:
        return str(1)
    else:
        return decimal(x//2)+str(x%2)
    
print(decimal(13))