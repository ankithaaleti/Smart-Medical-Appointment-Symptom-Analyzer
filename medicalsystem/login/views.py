from django.shortcuts import render,redirect
from django.views import View
from . models import User,Doctor,Admin   
# Create your views here.
class RegisterView(View):
    def get(self,request):
        return render(request,'login/register.html')
    def post(self, request):
        role = request.POST.get('role')
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if role == "user":
            age = request.POST.get('age')
            gender = request.POST.get('gender')
            if not name or not email or not password or not age or not gender:
                return render(request, "login/register.html", {
                "error": "All fields are required"
            })
            if User.objects.filter(email=email).exists():
                return render(request, "login/register.html", {
                "emailerror": "Email already registered"
            })
            User.objects.create(
                name=name,
                email=email,
                password=password,
                age=age,
                gender=gender
            )
        elif role == "doctor":
            specialization = request.POST.get('specialization')
            hospital=request.POST.get('hospital')
            if not name or not email or not password or not specialization:
                return render(request, "login/register.html", {
                "error": "All fields are required"
            })
            if Doctor.objects.filter(email=email).exists():
                return render(request, "login/register.html", {
                "emailerror": "Email already registered"
            })
            Doctor.objects.create(
                name=name,
                email=email,
                password=password,
                specialization=specialization,
                hospital=hospital
            )
        elif role == "admin":
            if not name or not email or not password :
                return render(request, "login/register.html", {
                "error": "All fields are required"
            })
            if Admin.objects.filter(email=email).exists():
                return render(request, "login/register.html", {
                "emailerror": "Email already registered"
            })
            Admin.objects.create(
                name=name,
                email=email,
                password=password
            )
        return redirect('login')
class LoginView(View):
    def get(self, request):
        return render(request, 'login/login.html')
    def post(self, request):
        role = request.POST.get('role')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if role == "user":
            user = User.objects.filter(email=email, password=password).first()
            if user:
                request.session['user'] = user.id
                return redirect('user_dashboard')
        elif role == "doctor":
            doctor = Doctor.objects.filter(email=email, password=password).first()
            if doctor:
                request.session['doctor'] = doctor.id
                return redirect('doctor_dashboard')
        elif role == "admin":
            admin = Admin.objects.filter(username=email, password=password).first()
            if admin:
                request.session['admin'] = admin.id
                return redirect('admin_dashboard')
        return render(request, 'login/login.html', {'error': 'Invalid Credentials'})
class UserDashboardView(View):
    def get(self, request):
        if 'user' not in request.session:
            return redirect('login')
        return redirect( 'http://localhost:3000')
class DoctorDashboardView(View):
    def get(self, request):
        if 'doctor' not in request.session:
            return redirect('login')
        return render(request, 'login/doctor_dashboard.html')
class AdminDashboardView(View):
    def get(self, request):
        if 'admin' not in request.session:
            return redirect('login')
        return render(request, 'login/admin_dashboard.html')
class LogoutView(View):
    def get(self, request):
        request.session.flush()
        return redirect('login')