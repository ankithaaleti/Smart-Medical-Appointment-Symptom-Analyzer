from django.shortcuts import render,redirect,reverse
from django.views import View
from login.models import Doctor
from . models import PatientHistory
# Create your views here.
class DisplayDoctor(View):
    def get(self,request,specialization):
        doctors = Doctor.objects.filter(specialization=specialization)
        return render(request, "bookappointment/displaydoctors.html", {
        "doctors": doctors,
        "specialization": specialization})
class BookAppointment(View):
    def get(self, request, doctor_id):
        disease = request.GET.get("disease")
        symptoms = request.GET.get("symptoms")
        request.session['disease'] = disease
        request.session['symptoms'] = symptoms
        doctors = Doctor.objects.get(id=doctor_id)
        return render(request, "bookappointment/book_appointment.html", {
            "doctor": doctors
        })
    def post(self, request, doctor_id):
        doctor = Doctor.objects.get(id=doctor_id)
        PatientHistory.objects.create(
            username=request.session.get('user'),
            symptoms=request.session.get('symptoms'),
            disease=request.session.get('disease'),
            doctor=doctor.name,
            appointment_date=request.POST.get("date")
        )
        return redirect('user_dashboard')