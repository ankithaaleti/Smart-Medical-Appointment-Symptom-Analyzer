from django.urls import path
from .views import LoginView, UserDashboardView, DoctorDashboardView, AdminDashboardView, LogoutView,RegisterView
urlpatterns = [
    path('', LoginView.as_view(), name='login'),
    path('user_dashboard/', UserDashboardView.as_view(), name='user_dashboard'),
    path('doctor_dashboard/', DoctorDashboardView.as_view(), name='doctor_dashboard'),
    path('admin_dashboard/', AdminDashboardView.as_view(), name='admin_dashboard'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
]