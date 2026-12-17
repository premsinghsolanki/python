# input always gives the input in str (). so we have to convert it according to the use case.
# we'll use  .strip() to handle whitespace, and .lower() for alphabets.
age = input ("Enter your age:").strip()
ageIs = int(age)
print ("Your age is",age , type(age))
print ("Your age is",ageIs , type(ageIs))
# print ("Your age after 2 year will be", age + 2)  # Raises type error because we can not add str() and int().
print ("Your age after 2 year will be", ageIs + 2)
adult = input("Are you adult. True or False:").strip().lower()  # Input gives str () -> we'll remove the white space and convert the letters in lower case.
isAdult = adult == "true"  # if input of adult matches then it'll print true else false.
print ("Are you adult", isAdult, type(isAdult))