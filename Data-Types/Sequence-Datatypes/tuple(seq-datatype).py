# Tuples are ordered-and-immutable collections used to store multiple-items in a single-variable.
# Once-created, tuple-elements cannot be modified and are accessed using indexing.
t1 = (1,)
print(type(t1))

t2 = ("Arch", "Linux", "Arch", 1, 2)
print(t2[3])
print(t2[-3])
# A tuple with a single-element must include a trailing-comma, otherwise Python treats it as a normal-value.
# I mean, instead of a tuple.
