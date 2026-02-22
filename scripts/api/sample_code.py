def calculate(a, b):
    # Messy logic with no error handling
    res = a / b
    return res

def get_user_data(user_id):
    # Inefficient way to do things
    users = [{"id": 1, "name": "Heman"}, {"id": 2, "name": "Gemini"}]
    for u in users:
        if u["id"] == user_id:
            return u
    return None
def MyBadFunction(X,y):
    # this is a bad function
    for i in range(len(X)):
        if X[i]==y: print("found it")
    return True