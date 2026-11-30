# Class List Manager - Group7
# MIS 211 Bonus Assignment (GitHub Teamwork)

names = ["Sara", "Noura", "Lama", "Reem", "Amal", "Lama"]

# ===== Each student adds her function BELOW this line =====

# Written by: Norah Alarifi (task 1)
def count_names(names):
    return len(names)


# Written by: Dona (task2)
def search_name(names, name):
  if name in names:
    return True
  else:
    return False


# Written by: Danah (task 3)
def sort_names(names):
    return sorted(names)


def main():
    print("Welcome to the Class List Manager!") 
    print("Class list:", names)

    # Each student calls her function here, for example: # print("Number of names:", count_names(names))
    print("Number of names:", count_names(names))
    print("Is Sara in the list?", search_name(names, "Sara"))
    print("Names in alphabetical order:", sort_names(names))

main()
