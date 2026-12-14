name = "prem"      # We can directly convert str(with digit) -> int/float  ; float -> int/str ; int -> float/str  ; str (with alphabet can not be converted into int/float. It'll show nameError). If a string holding a float value then it must be converted into float first then to the integer.
input = "47.5"
output = "56"
roll = 32
balance= 45.5
age = 56
# intName = float (name)
# print (intName)
intInput = int (float(input)) 
flOutput = float(output)
strRoll = str(roll)
strBalance = str(balance)
intBalance = int(balance)
floAge = float (age)
print (name)
print (flOutput)
print ("Type of input is ", type(input), "and the value is ", input, "Type of input after conversion is ", type(intInput), "and the value is ", intInput)
print ("Type of roll is ", type(roll), "and value is ", roll,  "Type of roll after conversion is ", type(strRoll), "and the value is ", strRoll)
print ("Type of balance is ", type(balance), "and value is ", balance,  "Type of balance after conversion is ", type(strBalance), "and the value is ", strBalance)
print ("Type of balance is ", type(balance), "and value is ", balance,  "Type of balance after conversion is ", type(intBalance), "and the value is ", intBalance)
print ("Type of age is ", type(age), "and value is ", age,  "Type of age after conversion is ", type(floAge), "and the value is ", floAge)