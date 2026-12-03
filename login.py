users = {
"user1":{'name':'Narges','l-name':'Pourhasan','age':20,'username':'nrgs005','password':"12345",'Tel-Id':'nrgs0001','Insta-Id':'nargesss_pn'},
"user2":{'name':'Nahal','l-name':'Mohammadi','age':21,'username':'nahal123','password':"56789",'Tel-Id':'nahl22','Insta-Id':'nahali1i'},
"user3":{'name':'Ahmad','l-name':'Yazdani','age':30,'username':'ahmad10','password':"152637",'Tel-Id':'ah33yazdani','Insta-Id':'yazd'},
}

print("1. Login")
if input("gozineh: ") == "1":
    username = input("username : ")
    password = input("password : ")
    me = None
    for key in users:
        if users[key]["username"] == username and users[key]["password"] == password:
            me = key
            break

    if me is None:
        print("username or password Error")
    else:
        print("login successful!")
        print("Update Account")
        if input("gozineh: ") == "1":
            print("Update Tel-Id")
            print("Update Insta-Id")
            c = input("gozineh: ")

            if c == "1":
                users[me]["telegram"] = input("New Tel-Id: ")
                print("Update successful")
            elif c == "2":
                users[me]["instagram"] = input("New Insta-Id: ")
                print("Update successful")

            print(users[me])
            