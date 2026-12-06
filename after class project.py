#part 1
#getting the information

name=input("what is your name? ")
club_name=input("what is your club name? ")

#part 2
#data types

member_number="8"
points="9.5"
active="true"
print("member number: ",member_number," data : ",type(member_number))
print("points: ",points," data : ",type(points))
print("active: ",active," data : ",type(active))

#part 3
#badge code

first_three=club_name[0:3]
last_letter=club_name[-1:]
print(first_three+last_letter)
club_name2=str(member_number)
print(member_number2)
#part 4
#concantination

print(member_number+points+active)