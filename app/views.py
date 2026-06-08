from django.shortcuts import render

# Create your views here.
from .models import Program, Student, Fee
from .serializers import ProgramSerializers, StudentSerializers, FeeSerializers
from rest_framework import viewsets


class ProgramViewSet(viewsets.ModelViewSet):
    queryset = Program.objects.all()
    serializer_class = ProgramSerializers
    

class FeeViewSet(viewsets.ModelViewSet):
    queryset = Fee.objects.all()
    serializer_class = FeeSerializers
    

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializers
    