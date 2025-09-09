# empty tuple
my_tuple =()
print(my_tuple)

#Tuple have integers
my_tuple=(1,2,3)
print(my_tuple)

#tuple with mixed data types
my_tuple=(1,"Hello",3.4)
print(my_tuple)

#nested tuple
my_tuple=("mouse", [8,4,6],(1,2,3))
print(my_tuple)
#accessing tuple elements using indexing
n_tuple=('p','e','r','m', 'i', 't')
print(my_tuple)
#nested index
print(my_tuple[0][3])
print(my_tuple[1][1])
#slicing
print("sliced: ", my_tuple[1:4])
#interacting through tuple
for letter in (my_tuple):
    print("Hello", letter)