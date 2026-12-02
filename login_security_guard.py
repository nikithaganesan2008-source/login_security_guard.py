# Login Attempt Control System
 
USERNAME = "admin"
PASSWORD = "admin123"
 
MAX_ATTEMPTS = 3
attempts = 0
 
print("===== Login Attempt Control System =====")
 
while attempts < MAX_ATTEMPTS:
    username = input("Enter Username: ")
    password = input("Enter Password: ")
 
    if username == USERNAME and password == PASSWORD:
        print("\n✅ Login Successful!")
        break
    else:
        attempts += 1
        remaining = MAX_ATTEMPTS - attempts
        print(f"\n❌ Invalid Credentials!")
        print(f"Remaining Attempts: {remaining}")
 
if attempts == MAX_ATTEMPTS:
    print("\n🔒 Account Locked! Maximum login attempts exceeded.")
