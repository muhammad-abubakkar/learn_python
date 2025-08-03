import sys

v1 = "123"
print("v1 is ", v1, "and it's id is", id(v1))
print("ref count for 123 is", sys.getrefcount("123"))
v1 = "456"
print("v1 is ", v1, "and it's id is", id(v1))
print("ref count for 123 is", sys.getrefcount("123"))

