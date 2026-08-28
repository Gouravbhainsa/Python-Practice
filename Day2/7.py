class user:

    def __init__(self, username, password):
        self.username = username
        self.__password = password

    def create_password(self, oldpassword, newpassword):
        if oldpassword == self.__password:
            self.__password = new_password
            print("Password Changed Successfully.")
        else:
            print("wrong Password.")

    def check_password(self,password):
        return password == self.__password

username = input("Enter Username:")
password = input("Enter password:")
user1 = user(username,password)
old_password  = input("Enter Old Password:")
new_password  = input("Enter New Password:")
user1.create_password(old_password,new_password)
check_password = input("Enter password to check:")
print("New correct password:", user1.check_password(check_password))
