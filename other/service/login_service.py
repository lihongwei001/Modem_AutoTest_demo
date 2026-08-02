def login(username, password,code):
    if username == 'admin' and password == '123456' and code == '8888':
        print("login successfully")
    else:
        print("Failed user login")