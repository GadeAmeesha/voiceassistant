import pywhatkit

def send_message(name, message):
    
    
    phone_number = "+919912776189"
    pywhatkit.sendwhatmsg_instantly(phone_number, message, wait_time=10)
    return "Message sent successfully"
