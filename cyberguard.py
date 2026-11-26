print("=============================================")
print("                CYBERGUARD v1.0")
print("      PERSONAL SECURITY MONITORING SYSTEM")
print("=============================================")

print("\nWelcome, Security Analyst!")

print("\nYour mission is to monitor account")
print("information and identify potential threats.")

print("\nStarting security assessment...")

print("\nPlease provide the account information below.")

username = input("Enter username: ")
username = str(username)

email = input("Enter email address: ")

password = input("Enter password: ")

age = int(input("Enter age: "))

account_balance = float(input("Enter account balance: "))

ip_address = input("Enter IP address: ")

failed_attempts = int(input("Enter failed login attempts: "))

account_status_input = input("Is the account Active or Inactive? ")

if account_status_input.lower() == "active":
   account_status = True
else:
   account_status = False


print("\n--- DATA TYPE VERIFICATION ---")

print(type(username))
print(type(email))
print(type(password))
print(type(age))
print(type(account_balance))
print(type(ip_address))
print(type(failed_attempts))
print(type(account_status))



print("\n--- SECURITY THREAT DETECTION ---")

if failed_attempts == 0:
    print("No failed login attempts detected.")

elif failed_attempts >= 1 and failed_attempts <= 4:
    print("[WARNING] Low security alert.")

else:
    print("[CRITICAL] Multiple failed login attempts!")
    print("[WARNING] Possible brute-force attack detected.")



print("\n--- ACCOUNT STATUS CHECK ---")

if account_status == True:
    print("Account is ACTIVE.")
    
    if failed_attempts < 5:
        print("No critical login threat detected.")

else:
    print("[WARNING] Account access is currently disabled.")



print("\n--- PASSWORD STRENGTH ASSESSMENT ---")

password_length = len(password)

if password_length < 8:
    password_assessment = "WEAK"
    print("Password Assessment: WEAK")

elif password_length <= 11:
    password_assessment = "MODERATE"
    print("Password Assessment: MODERATE")

else:
    password_assessment = "STRONG"
    print("Password Assessment: STRONG")



if account_status == False:
    threat_level = "ACCOUNT INACTIVE"

elif failed_attempts >= 5:
    threat_level = "HIGH"

else:
    threat_level = "LOW"



print("\n========================================")
print("         CYBERGUARD SECURITY REPORT")
print("========================================")

print("\nUSER INFORMATION")
print("----------------------------------------")

print("Username:", username)
print("Email:", email)
print("Age:", age)
print("Account Balance:", account_balance)
print("IP Address:", ip_address)

if account_status == True:
    print("Account Status: ACTIVE")
else:
    print("Account Status: INACTIVE")

print("\nSECURITY ANALYSIS")
print("----------------------------------------")

print("Password Assessment:", password_assessment)
print("Failed Login Attempts:", failed_attempts)

print("\nTHREAT DETECTION")
print("----------------------------------------")

if account_status == False:
    print("[WARNING] Account access is currently disabled.")

elif failed_attempts == 0:
    print("No failed login attempts detected.")
    print("No critical login threat detected.")

elif failed_attempts <= 4:
    print("[WARNING] Low security alert.")

else:
    print("[CRITICAL] Multiple failed login attempts!")
    print("[WARNING] Possible brute-force attack detected.")

print("\nFINAL SECURITY STATUS")
print("----------------------------------------")

print("THREAT LEVEL:", threat_level)

print("\nRECOMMENDATION:")

if account_status == False:
    print("Investigate the account status before restoring access.")

elif failed_attempts >= 5:
    print("Investigate the login activity and secure the account immediately.")

elif failed_attempts >= 1:
    print("Monitor the account for further suspicious login activity.")

else:
    print("Continue monitoring the account regularly.")

print("\n========================================")
print("       END OF SECURITY REPORT")
print("========================================")


