def tuple_pro(tup):
    product = 1
    for num in tup:
        product *= num
    return product

tup1 = (4,3,2,2,-1,18)
tup2 = (2,4,8,8,3,2,9)

print("Product of tup1:", tuple_pro(tup1))
print("Product of tup2:", tuple_pro(tup2))