a = "Hello, World!"
print(a.split(","))

a = "fakhar"
b = "aman"
c = a + "           "+ b
# print(c)
name = "asadddddddddddddd"
name22 = "waqadsh"
greeting = f"hey {name}, hello how are you  where are"

print(greeting)



#  operator
#  equal to operator

a = 5

b = a


c = type(a)
d = type(b)
r = type(d)


print(c)
print(r)

# we will learn about lists and tuples


my_list = ["i am the best"]


my_list = ["sarfaraz", "usman", 5]
my_tuple = ("umer", "champu", "sarfaraz")

print(my_list[:2])      # Output: ['sarfaraz', 'usman']
print(my_list[0:2])     # Output: ['sarfaraz', 'usman']
print(my_tuple)         # Output: ('umer', 'champu', 'sarfaraz')


second_list = [20, 30, 40, 500, 600]
second_list.sort() 
print("Highest value is:", second_list[-2])