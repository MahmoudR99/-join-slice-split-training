                                #join & slice & split training 
sports = "football basketball tennis" #make it list
sports_list = sports.split()
print(sports_list)

dates = ["day", "month", "year"] #make it only one sentence
joined_dates =  ' '.join(dates)
print(joined_dates)

numbers = "10-20-30-40-50"      #make it list
numbers_as_a_list = numbers.split('-')
print(numbers_as_a_list)

space = ["sun", "mon", "stars"] #make it one string
joined_space = ' '.join(space)
print(joined_space)

hundreds = [100, 200, 300, 400, 500, 600] #هات العناصر من 200 لحد 500
print(hundreds[1:5])

numbers_2 = [2, 4, 6, 8, 10, 12] #print first three items
print(numbers_2[0:3])

some_letters = "Programming" #print the letters from  3 to 7 
print(some_letters[3:8])

full_name_as_a_list =  "Ali Omar Taha" #make it list
splited_full_name_as_a_list = full_name_as_a_list.split()
print(splited_full_name_as_a_list)

numbers_3 = [1, 2, 3, 4, 5, 6, 7, 8, 9] 
print(numbers_3[0:10:2])
                                