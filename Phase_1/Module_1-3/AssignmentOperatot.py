a = 5
print (type(a), "and original value of a = ", a)
b = -7
print (type(b), "and original value of b = ", b)
c = 8.0
print (type(c), "and original value of c = ", c)
d = 4
print (type(d), "and original value of d = ", d)
e = 9.0
print (type(e), "and original value of e = ", e)
addAC = a + c   # addition of int and float gives float.
print  ("Type and Sum of A and C are", type(addAC), addAC)
a += 5
print ("Value of a after using addition compound operator a += 5 is ",a)
b -= 5
print ("Value of b after using substraction compound operator b -= 5 is ",b)
c *= 5
print ("Value of c after using multiplication compound operator c *= 5 is ",c)
d /= 2  # division always gives the result in float.
print ("Value of d after using division compound operator d /= 2 is ",d)
e //= 4  # floor division always drops the decimal value and moves towerds  -infinity. eg: 3//-7 = -0.427 == -1 and -2//-3 = 0.66 == 0
print ("value of e after using floor division compound operator e //= 4 is ", e)
c %= 4  # modulo operator gives remainder.
print ("Value of c after using modulo compound operator c %= 4 is ", c)
d **= 10  # value of d = 2 to the power 10 = 1024.
print ("Value of d after using exponentiation compound operator d **= 2 is ", d)
j = 9%5
print (j)