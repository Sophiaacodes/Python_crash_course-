import json

def get_stored_username():
	'''get stored user if aviable'''
	filename = 'username.json'
	try:
		with open(filename) as f:
			username = json.load(f)
	except FileNotFoundError:
		'''
		username = input("what's your name? ")
		with open (filename, 'w') as f:
			json.dump(username, f)
			print(f"We'll remember you when you come back, {username}")
		'''
		return None

	else:
		'''
		print(f"welcome back,{username}")
		'''
		return username


def get_new_username():
	'''prompt for new username'''
	username = input("what's your name? ")
	filename = 'username.json'
	with open (filename, 'w') as f:
		json.dump(username, f)
	return username


def greet_user():
	'''Greet users by name'''
	username = get_stored_username()
	if username:
		print(f"Welcome back {username}")
	else:
		username = get_new_username()
		print(f"We'll remember you when you come back, {username}")


greet_user()