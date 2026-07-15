print("-----Welcome to Driving Registry Portal-----")
print("Please Register Here.")
name = input("Enter your Name: ")
age=int(input("Enter your Age: "))

if (age<16):
    print("Only 18 and Above are Allowed.")
elif(age<18):
    print("You might be eligible for a Learner's Permit.")
elif (age<=60):
    print("You are eligible for driving test. If you pass it you will get the permit.")
elif (age>60):
    print("You will need to give a driving test before getting permit.")
