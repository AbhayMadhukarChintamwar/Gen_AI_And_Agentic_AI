users_db = [
    {'name': 'Alice', 'salary':50000},
    {'name': 'Bob', 'salary':60000},
    {'name': 'Charlie', 'salary':70000}
]

def fetch_users():
    print('Connecting to DB...')

    for user in users_db:  # simulation of teching users from database
        print(f'Fetching {user['name']}')
        yield user  # pause here and return user to caller

    print('DB closed')

def process_user(user):
    print(f'Processsing {user['name']}')
    return user['salary'] *0.1


newuser = []


# iterate generator
for user in fetch_users():
    result = process_user(user)
    newuser.append(result)

print(newuser)