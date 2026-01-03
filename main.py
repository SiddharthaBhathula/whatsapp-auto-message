import pywhatkit as pyw

phone = input("Enter phone number with country code (ex: +91XXXXXXXXXX): ")
message = input("Enter message: ")
hour = int(input("Enter hour (24-hour format): "))
minute = int(input("Enter minute: "))

pyw.sendwhatmsg(phone, message, hour, minute)
