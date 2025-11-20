#John Carrington

#function one takes input list and returns the biggest number in the list
def biggest_num(list):

    list.sort()
    
    return list[-1]

#function two capitalizes a string like you are yelling because someone cant hear you
def i_cant_hear_you(string):

    return string.upper()#found in textbook

#Tests for function one input a list and manualy check if the correct output is given printing either pass or fail as well as the test number 
max_num = biggest_num([5,3,1,8,9,10,4,7])

if max_num==10:
    print("pass.1.1")
else:
    print("fail.1.1")

max_num = biggest_num([5,6,1,4,4,4,8,3,2])

if max_num==8:
    print("pass.1.2")
else:
    print("fail.1.2")

max_num = biggest_num([2,4,8,4,2,6,5,6,9])

if max_num==9:
    print("pass.1.3")
else:
    print("fail.1.3")

print()

#Tests for function 2 print strings to see if they are capitalized 
string=i_cant_hear_you("what is your name?")
print(string)

string=i_cant_hear_you("how are you?")
print(string)

string=i_cant_hear_you("what is your order?")
print(string)