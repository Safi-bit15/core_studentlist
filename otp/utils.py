from django.core.mail import send_mail
from django.conf import settings
from .models import OTP

def send_otp_email(email, code):
    subject = "Your OTP Code"
    message = f"Your OTP code is {code}. It expires in 5 minutes."
    send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email])

def verify_otp(target, code):
    qs = OTP.objects.filter(target=target, used=False).order_by('-created_at')
    if not qs.exists():
        return False, "No OTP found"
    otp = qs.first()
    otp.attempts += 1
    otp.save(update_fields=['attempts'])
    if otp.check_code(code):
        otp.used = True
        otp.save(update_fields=['used'])
        return True, "Verified"
    if otp.attempts >= 5:
        otp.used = True
        otp.save(update_fields=['used'])
        return False, "Too many attempts"
    return False, "Invalid code"
