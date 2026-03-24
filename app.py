def welcome():
print("welcome to  the app")
welcome()

def user_login(username,name,password):
stored_username,password):
stored_password="password123"
if username==stored_username and password==stored_password:
print("Login successful!")
else:
print("Invalid username or password.")

task=[]

def add_task(task_name):
tasks.append(task_name)
print(f"task '{task_name}' added!")

def list_tasks():
if tasks:
print("tasks")
for task in tasks:
print(f "-{task}")
else:
print("no task avaible.")

def send_notification(message):
print(f"notificaion:{message}")

<<<<<<< HEAD
print("login succesfull")
=======
print("task added!")
>>>>>>> feature/task-management
