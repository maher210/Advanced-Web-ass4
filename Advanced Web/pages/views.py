from django.shortcuts import render
from .models import Person
from datetime import datetime
dateOfBirth=datetime(2004, 6, 21)
def index(request):
    info = {
        "name": "maher",
        "student_id": 120220401,
        "date_of_birth":dateOfBirth,
        "address": "Gaza-talelhwa",
        "hobbies": "basketball,swimming,running",
        "Email":"",
    }
    return render(request,'pages/index.html',info)
def home(request):
    
    return render(request,'pages/home.html',{"person":Person.objects.all()})
