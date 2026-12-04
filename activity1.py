#part 1
#getting the information

name=input("what is your real name adgent?")
favriout_gadet=input("what is your favriout gadet?")

#part 2
#storing data of height ,agdent number,active_status,mission count

adgent_height=180.56
agdent_number=7
active_status=True
mission_count=87

#part 3
#Printing the imformation

print("name : ",name," data : ",type(name))
print("favriout gadet : ",favriout_gadet,"data : ",type(favriout_gadet))
print("mission count : ",mission_count,"data : ",type(mission_count))

#part 4
#typecasting

mission_count2=str(mission_count)
print("mission count : ",mission_count2,"data : ",type(mission_count2))

#part 5
#indexing,slicing and cancattination

first_three=name[0:3]
last_letter=name[-1:]
print(first_three+last_letter)