products = [("Nail Paint",100),("Face Polish",200),
("Eye Liner",150),("Mascara",225) ]

print(products)
print("_" * 60)
# for prod in products:
#     print(*prod,sep="\t:\t")

print("_" * 60)
prices_list = []
for prod in products:
    prices_list.append(prod[1]* 0.9)
print(prices_list)
print("_" * 60)

def ex_prod(p):
    return p[1] * 0.9

# prices_list_new = map(ex_prod,products)
# print(type(prices_list_new))
# for price in prices_list_new:
#     print(price,end=' ')
# print("\n","_" * 60)

prices_list_new_1 = list(map(ex_prod,products))
print(prices_list_new_1)
print("\n","_" * 60)
amt_to_pay = 0.8
prices_list_new_2 = list(map(lambda p:p[1] * amt_to_pay,products))
print(prices_list_new_2)
print("\n","_" * 60)
prices_list_new_3 = [p[1] * 0.8 for p in products] # comprahension
print(prices_list_new_3)
print("\n","_" * 60)
print("\n","_" * 60)