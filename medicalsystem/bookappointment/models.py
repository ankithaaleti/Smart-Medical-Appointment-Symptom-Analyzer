from django.db import models
class PatientHistory(models.Model):
    username = models.CharField(max_length=100)
    symptoms = models.TextField()
    disease = models.CharField(max_length=100)
    doctor = models.CharField(max_length=100)
    appointment_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

# Create your models here.
