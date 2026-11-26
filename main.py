print("========================================")
print("           CYBERGUARD v1.0")
print("     PERSONAL SECURITY MONITORING SYSTEM")
print("========================================")
print()
print("Welcome, Security Analyst!")
print()
print("Your mission is to monitor account")
print("information and identify potential threats.")
print()
print("Starting security assessment...")
print()

username = str(input("Username: "))
email = str(input("Email address: "))
password = str(input("Password: "))
age = int(input("Age: "))
ip_address = str(input("IP address: "))
failed_attempts = int(input("Failed login attempts: "))
monitoring_hours = float(input("Monitoring period in hours (for example, 24.0): "))
account_status_input = str(input("Account status (Active or Inactive): "))

if account_status_input.lower() == "active":
    account_active = True
    account_status_report = "ACTIVE"
else:
    account_active = False
    account_status_report = "INACTIVE"

if len(password) < 8:
    password_assessment = "WEAK"
else:
    if len(password) < 12:
        password_assessment = "MODERATE"
    else:
        password_assessment = "STRONG"

input_types_are_correct = (
    type(username) == str
    and type(email) == str
    and type(password) == str
    and type(age) == int
    and type(ip_address) == str
    and type(failed_attempts) == int
    and type(monitoring_hours) == float
    and type(account_active) == bool
)

if input_types_are_correct:
    print("\nInput data types verified.")
else:
    print("\nInput data type check failed.")

print()
print("========================================")
print("       CYBERGUARD SECURITY REPORT")
print("========================================")
print()
print("USER INFORMATION")
print("----------------------------------------")
print("Username: " + username)
print("Email: " + email)
print("Age: " + str(age))
print("IP Address: " + ip_address)
print("Account Status: " + account_status_report)
print("Monitoring Period (hours): " + str(monitoring_hours))
print()
print("SECURITY ANALYSIS")
print("----------------------------------------")
print("Password Assessment: " + password_assessment)
print("Failed Login Attempts: " + str(failed_attempts))
print()
print("THREAT DETECTION")
print("----------------------------------------")

if failed_attempts == 0:
    print("No failed login attempts detected.")
else:
    if failed_attempts < 5:
        print("[LOW] Low security alert: failed login attempts detected.")
    else:
        print("[CRITICAL] Multiple failed login attempts!")
        print("[WARNING] Possible brute-force attack detected.")

if account_active == False:
    print("Account access is currently disabled.")
else:
    if failed_attempts < 5:
        print("No critical login threat detected.")

print()
print("FINAL SECURITY STATUS")
print("----------------------------------------")

if failed_attempts >= 5:
    threat_level = "HIGH"
else:
    if failed_attempts > 0:
        threat_level = "MEDIUM"
    else:
        threat_level = "LOW"

print("THREAT LEVEL: " + threat_level)
print()
print("RECOMMENDATION:")

if failed_attempts >= 5:
    print("Investigate the login activity and secure")
    print("the account immediately.")
else:
    if account_active == False:
        print("Confirm the account should remain inactive.")
        print("Review any failed login activity.")
    else:
        if failed_attempts > 0:
            print("Monitor the account for further failed")
            print("login attempts.")
        else:
            print("No failed login activity requires follow-up.")

print()
print("========================================")
print("       END OF SECURITY REPORT")
print("========================================")
