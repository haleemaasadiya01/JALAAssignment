# Q3: different import styles
import mypackage.class_one
from mypackage.class_two import ClassTwo

# Q6: alias import
import mypackage.class_one as c1

# Q4 & Q5: use both classes and show constructor execution
one = mypackage.class_one.ClassOne("main program")
two = ClassTwo(10)

print(one.greet())
print("ClassTwo compute():", two.compute())
print(two.use_class_one())

alias_obj = c1.ClassOne("alias import")
print(alias_obj.greet())
