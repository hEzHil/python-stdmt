def my_func1():
    print("Hello World")

my_func1()



def tax_calculation():
    pass 
print(tax_calculation())


def name(fname, lname):
    print(fname + " " + lname)

name("ezhil", "H")


""" default parameter value """
def my_func2(country = "India"):
    print("Hello I'm from " + country)

my_func2()
my_func2("United Kingdoms")


""""  key word arguments """
def my_func3(animal, name):
    print("I have ", animal)
    print("my",animal + "'s name is ", name)

my_func3(name = "Goldy", animal="Tiger")


""" Positional arugument"""
def my_func4(p1,p2,p3,p4):
    print(p1, p2, p3, p4)

""" my_func4(p1 = 2, 2, 3,5) do not do like this """

""" can code like this method. because python will see the positional aruguments """
my_func4(10, 30 , p3= 2, p4=10)     


"""position only arugments"""
def pos_only(name, /):
    print("my name is ", name)
"""below lint will give an error because of position only arugment, 
for that we want to add / in the parameter. 
So that we should only pass the arugument instead of using paramater position name """
"""pos_only(name="Ezhil")"""

pos_only("ezhil")


"""Keyword only aruguments"""
def keywrd_only(* ,name):
    print("My name is ", name)

"""This below line will not execute it will throw type error 
because this is keyword only aruguments, 
so want to pass keyword in the aruguments"""
"""keywrd_only("Ezhil")"""

keywrd_only(name= "Ezhil")


""" combining both positional only arg and arguments only arg
before "/" it is positional only argumen and after "*" it is keyword only argument"""

def pos_key(a1, a2, /, *, b1, b2):
    print(a1, a2, b1, b2)

pos_key("Ezhil", "Mahil", b1= 2, b2= 3)


def key1(*p1, **p2):
    print(p1)
    print(p2)

key1("Ezhil", "Mahil", p1= "Ajay", v1="he", v2="is", v3="monster")

"""Scope of a variable"""
x = 300

def myfunc():
  x = 200
  print(x)

myfunc()

print(x)


"""Golbal keyword inside the function using global keyword"""
def myfunc():
  global y
  y = 900

myfunc()

print(y)
