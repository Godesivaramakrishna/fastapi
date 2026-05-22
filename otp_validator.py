import email
import random
import smtplib
from email.message import EmailMessage

otp = ""
for i in range(6):
    otp += str(random.randint(0, 9))

print(otp)

server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()

from_mail = "godesivaramakrishna@gmail.com"
server.login("godesivaramakrishna@gmail.com","nhgx cfyu tvqw jycr")
to_mail = input("Enter your email: ")

msg = EmailMessage()
msg['subject'] = "OTP Verification"
msg['from'] = "godesivaramakrishna@gmail.com"
msg['to'] = to_mail
msg.set_content(f"Your OTP is {otp}")

server.send_message(msg)

print("OTP sent to your email")

input_otp = input("Enter the OTP sent to your email: ").strip()
if input_otp == otp:
    print("OTP verified successfully!")
else:
    print("Invalid OTP. Please try again.")

server.quit()
