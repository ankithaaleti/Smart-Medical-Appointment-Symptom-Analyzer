from django.urls import path
from .views import DisplayDoctor,BookAppointment
urlpatterns=[path('<str:specialization>/',DisplayDoctor.as_view(),name='display'),
             path('bookappointment/<int:doctor_id>/', BookAppointment.as_view(), name='bookappointment'),]