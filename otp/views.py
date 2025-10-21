from django.shortcuts import render, redirect
from django.contrib import messages
from .models import OTP
from .utils import send_otp_email, verify_otp

def request_otp(request):
    if request.method == "POST":
        email = request.POST.get("email")
        otp, code = OTP.create_otp(target=email, user=None, ttl_seconds=300)
        send_otp_email(email, code)
        request.session['otp_target'] = email
        messages.success(request, f"OTP sent to {email}. Check your inbox.")
        return redirect("otp-verify")
    return render(request, "otp/request_otp.html")

def verify_otp_view(request):
    target = request.session.get("otp_target")
    if request.method == "POST":
        code = request.POST.get("code")
        ok, info = verify_otp(target, code)
        if ok:
            messages.success(request, "OTP verified successfully.")
            return redirect("home")
        else:
            messages.error(request, info)
    return render(request, "otp/verify_otp.html", {"target": target})

# Create your views here.
