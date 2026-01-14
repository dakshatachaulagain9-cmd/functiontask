#que1
# items=['sql', '123', 'python']
# result=list(filter(lambda x:x.isalpha(),items))
# print(result)


#que2
# products=[
#     {'id':1,'name':'laptop','instock':True},
#     {'id':2,'name':'smartphone','instock':False}
# ]
# result=list(filter(lambda p:p['instock'], products))
# print(result)


#que3
# course=[
#     {'title':'Ancient Civilizations','genre':'history'},
#     {'title':'Corporate Finance','genre':'commerce'},
#     {'title':'Modern World History','genre':'history'}
# ]
# result=list(filter(lambda x: x['genre']=='history',course))
# print(result)


#que4
# price=[100, 50, 200, 75]
# result=list(map(lambda p:p-(p*20/100),price))
# print(result)


#que5
# price=[100, 50, 200, 75]
# discounted_price=list(map(lambda x:x*0.8,price))
# print(discounted_price)


#que6
# def skip_two(lst):
#     return lst[1:12:3]
# data=['a','b','c','d','e','f','g','h','i','j','k','l','m','n']
# result=skip_two(data)
# print(result)


#que7
# def remove_at_idx(lst, idx):
#     new_list=[]
#     for i in range(len(lst)):
#         if i !=idx:
#             new_list.append(lst[i])
#     return new_list


#que8
# user_input = input("Enter your message: ")
# cleaned = ''.join(map(lambda ch: ch if ch.isalnum() else '#', user_input))
# print("Cleaned message:", cleaned)


#que9
users_db={}
def register_user(username, password,email):
    if username in users_db:
        return "Username already exists"
    else:
        users_db[username]={"password": password,"email":email}
        return f"Registration successful for {username}"
def login_user(username,password):
    if username not in users_db:
        return "User not found"
    elif users_db[username]["password"]!=password:
        return "Incorrect password"
    else:
        return f"Welcome back,{username}"
print(register_user("ram", "ram123", "ram@email.com"))
print(register_user("shyam", "shyam456", "shyam@email.com"))
print(register_user("hari", "hari231", "hari@email.com"))
print(login_user("ram", "ram123"))       
print(login_user("shyam", "wrongpass"))  
print(login_user("unknown", "test"))     
