import smtplib

from email.message import EmailMessage

receiver = 'helloworldbroski@hotmail.com'
sender = 'krishherosylhet@gmail.com'
app_pass = 'mdcnvirvexhcjjlb'

msg = EmailMessage()
msg['Subject']='price change of the product'
msg['From']=sender
msg['To']=receiver
msg.set_content(f"This is a message from the python automated price tracking system. Recently, your products price has volatiled. Currently, the product price is ")
server = smtplib.SMTP_SSL("smtp.gmail.com",465)
server.login(sender,app_pass)
server.send_message(msg)
server.quit()
print("your product price update has been emailed")