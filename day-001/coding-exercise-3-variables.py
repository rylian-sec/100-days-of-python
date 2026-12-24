# Use variables to switch the contents of two glasses.

glass1 = "milk"
glass2 = "juice"

# We need a third container to hold the contents of one of the glasses. We can put the contents of glass1 into glass3. Then we put
# the contents of glass2 into glass1. Finally, we put the contents of glass 3, that was originally in glass1, into glass2.

glass3 = glass1
glass1 = glass2
glass2 = glass3

# uncomment line 15 and print results to know the solution is viable.

# print("Glass 1 contains " + glass1 + " and glass 2 contains " + glass2 + ".")
