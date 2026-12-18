#ask for user name
name = input("what's your name? ").strip().title()
#strip removes space befor and after but not between

#split user's name into first name and last name 
first, last = name.split(" ")

#say hello to user
print(f"hello, {first}")
