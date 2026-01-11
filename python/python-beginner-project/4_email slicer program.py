email = 'seakleng123@gamil.com'

# Find the index or position of the '@'
index = email.index('@') 
print(f'The index or position of the @ is: {index}.')

# Find the usernamne
username = email[:index]
print('Username:', username)

# Fine the domain name
domain = email[index:]
print('Domain:', domain)

