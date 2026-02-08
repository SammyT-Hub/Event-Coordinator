guests = {}

# Generator function that reads guest names and ages from a text file and adds them to the `guests` dictionary. 
# It also allows new guests to be added to the dictionary using the `.send()` method.
def read_guestlist(file_name):
  text_file = open(file_name,'r')
  while True:
    line_data = text_file.readline().strip().split(",")
    if len(line_data) < 2:
    # If no more lines, close file
      text_file.close()
      break
    name = line_data[0]
    age = int(line_data[1])
    guests[name] = age
    added_guest = yield line_data
    if added_guest != None:
      # if `.send()` method is used, add value to `guests` dictionary
      guests[added_guest[0]] = int(added_guest[1])

# Initialising iterator
guestlist = read_guestlist("guest_list.txt")

# Adding guests in `guestlist` to `guests` dictionary
count = 0
for guest in guestlist:
  count += 1
  if count == 10:
    guestlist.send(["Jane", "35"])  # sending new guest to generator function after 10 guests have been read from file
print("The guests are:") 
print(guests)

# Generating list of people who are over 21.
guests_over_21 = (name for name in guests.keys() if guests[name] >= 21)
print("\nThe guests over 21 are:")
print(list(guests_over_21))


# Assigning guests to tables, seats and meals.

import itertools

# Building iterator for meals
foods = ["Chicken", "Beef", "Fish"]
food_selector = itertools.cycle(foods)

# Iterable for seats at each table
seats = [x for x in range(1, 6)]

# Generator function to assign meals to seats at each table
def table(table_number):
  for seat in seats:
    food = next(food_selector)
    yield (food, f"Table {table_number}", f"Seat {seat}")

# Iterator for guests to be seated
dinner_guests = iter(guests)

# Generator function to assign guests to seats and meals at tables
def seating_plan(table):
  for i in range(5):
    yield (next(dinner_guests), next(table))

# Printing seating plan for each table
print("\nThe seating plan is as follows:")
table_1_seats = seating_plan(table(1))
for seat in table_1_seats:
  print(seat)

table_2_seats = seating_plan(table(2))
for seat in table_2_seats:
  print(seat)

table_3_seats = seating_plan(table(3))
for seat in table_3_seats:
  print(seat)

