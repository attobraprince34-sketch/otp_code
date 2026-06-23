import random
from django.core.mail import send_mail

from config import settings

def generer_otp():
    return str(random.randint(100000, 999999))



# ENVOI de mail
def send_otp(user, otp_code):
    subject = "VOTRE OTP"
    message = f"Salut {user.username}, votre code OTP est:{otp_code}"
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False)
