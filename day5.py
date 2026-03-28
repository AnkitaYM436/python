# list= [7,3,9,2,8]
# list.sort()
# print(list)
# print(list[-2])


# #descending order is comeing by reverse =True in given list we have to add 0 at the end of the list
# list =[0,1,0,3,12]
# list.sort(reverse=True)
# print(list)



# #another method for above code in given list we have to add 0 at the end of the list
# list =[0,1,0,3,12]
# for i in list:
#     if i == 0:
#         list.remove(i)
#         list.append(i)
# print(list)        


#if we need to check the common elements in given list
# A =[1,2,3]
# B =[2,3,4]
# C =[3,4,5]
# for i in A:
#     if i in B and i in C:
#         print(i)


# #while loop syntax
# i=1
# while i<=5:
#     print(i)
#     i+=1



# #in while loop printing the odd and even numbers
# even =0
# odd =0
# i=1
# while i<=15:
#     if i%2 == 0:
#         even = even+1
#     else:
#         odd = odd+1
#     i+=1
# print("even=",even)
# print("odd=",odd)

#sum of elements by using while loop
# list =[1,2,3,4,5,6,7,8,9,10]
# sum=0
# i=1
# while i<=10:
#     sum=sum+i
#     i+=1
#     print("Sum=",sum)    



# #to print the 1245 in reverse 5421
# for i,j in zip(range(1,6),range(5,0,-1)):
#       if i == 3 and j == 3:
#             continue
#       print(i," ",j)


#
for i in range(1,4): # outer loop ==>row's
    for j in range(1,4):# inner loop ==>column's if error is ocuur 99% problem in inner 
        print(i, end = " ")
    print()    