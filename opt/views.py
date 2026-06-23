from django.shortcuts import render, redirect
from .models import OTP
from django.contrib.auth.models import User
from .otp import generer_otp, send_otp
from .forms import OTPForm, LoginForm
from django.contrib.auth import login
# Create your views here.


# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++

def index(request):
    return render(request, 'index.html')

#login
def register(request):
    
    if request.method == "POST":
        form = LoginForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data["password"])
            user.is_active=False
            user.save()

            otp_code = generer_otp()
            OTP.objects.create(user=user, code=otp_code)
            send_otp(user, otp_code)

            request.session["user_id_verification"]=user.id

            return redirect("verify_otp")
        else:
            error = form.errors
            return render(request, 'login.html', {"error":error})
    else:
        form = LoginForm()


    return render(request, 'login.html', {"form":form})

# verification du login 
def verify_otp(request):

    user_id = request.session.get("user_id_verification")

    if not user_id:
        return redirect("login")
    
    user = User.objects.get(id=user_id)

    if request.method == "POST":
        form = OTPForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data["code"]
            otp = OTP.objects.filter(user=user, code=code).first()

            if otp and otp.is_valid():

                user.is_active =True
                user.save()
                login(request, user)

                request.session.pop("user_id_verification", None)
                return redirect("dashboard")
            else:
                form.add_error("code", "otp expiré ou code invalide")
               

                return render(request, 'verify_otp.html')
    
    else:
        form = OTPForm()
    
    return render(request, 'verify_otp.html', {"form":form})

# dashboard
def dash(request):
    return render(request, 'dashboard.html')
