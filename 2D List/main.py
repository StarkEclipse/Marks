# list1=[
#     [1,3,0],
#     [6,8,3],
#     [9,68,3]
# ]

# for i in list1:
#     print(i)
    
rows = int(input("Enter the number of rows: "))
coloumbs = int(input("Enter the number or coloumbs: "))

mainlist = [

]

for i in range(rows):

    temp = []

    for j in range(coloumbs):
        x = int(input("Enter your element: "))
        temp.append(x)
    mainlist.append(temp)

for item in range(rows):
    print(mainlist[item][item])



# Diagonal elements






