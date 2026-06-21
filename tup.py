# rows=5
# for i in range(1,rows+1):
#     res=""
#     for j in range(1,i+1):
#         res+="*"+" "
#     print(res)







# def sqare_pattern(size,char):
#     for i in range(size):
#         print(char*size)
# sqare_pattern(4,"#")


width = 5

for i in range(1, width + 1, 2):
    spaces = (width - i) // 2
    print(" " * spaces + "*" * i)

for i in range(width - 2, 0, -2):
    spaces = (width - i) // 2
    print(" " * spaces + "*" * i)






