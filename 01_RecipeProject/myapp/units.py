from myapp.models import Student, Subject
import time
from django.core.mail import send_mail
from django.conf import settings

def send_mail_to_clint():
    subject = "The mail is from django server"
    message = "This is a test message from Django server email"
    from_email = settings.EMAIL_HOST_USER
    recipent_list = ["vishalfullstack1@gmail.com"]

    send_mail(subject, message, from_email, recipent_list)

