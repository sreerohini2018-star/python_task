#Write a program to simulate a simple login system (username & password check)
username = "user"
password = "1234"

u = input("Username: ")
p = input("Password: ")

if u == username and p == password:
    print("Login success>>>")
else:
    print("Wrong detailsXXX")
