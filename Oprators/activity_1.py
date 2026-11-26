field1 = 120
field2 = 90
field3 = 123
field4 = 117
field5 = 102

total_harvested = (field1 + field2 + field3 + field4 + field5)
number_of_feilds = 5
avarage_harvested_of_field = (total_harvested/number_of_feilds)


print (f"The total number of feilds are {number_of_feilds}!\nAnd the avarage harvestments of the feild is {avarage_harvested_of_field}!")

price = 25
price_of_total_harvest = total_harvested*price

print(f"The price for each harvest is {price}.\nThe price of the total of all the harvest is {price_of_total_harvest}.")

num_of_bags = total_harvested // 15
leftovers = total_harvested % 15

print(f"The harvestments can fit {num_of_bags} bags.\nAnd also be left with {leftovers} of leftover harvesments which couldnt fit in a full bag.")

last_year = 108
better_than_last_year = (avarage_harvested_of_field > last_year)
same_as_last_year = (avarage_harvested_of_field == last_year)
atleast_as_good = (avarage_harvested_of_field >= last_year)

print(better_than_last_year, same_as_last_year, atleast_as_good)

total_harvested += 30

print(total_harvested)