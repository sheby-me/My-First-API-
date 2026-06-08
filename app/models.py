from django.db import models

# Create your models here.

    
class Fee(models.Model):
    
    admission_fee=models.PositiveIntegerField(max_length=10)
    tution_fee=models.PositiveIntegerField(max_length=10)

    def __str__(self):
        return str(self.tution_fee)
    
class Program(models.Model):
    name=models.CharField(max_length=50)
    Plo=models.TextField()
    Elo=models.TextField()
    fee=models.ForeignKey(Fee,on_delete=models.CASCADE,name='Fee')

    def __str__(self):
        return self.name

class Student(models.Model):
    student_name=models.CharField(max_length=50)
    program=models.ForeignKey(Program,on_delete=models.CASCADE,name='Program')

    def __str__(self):
        return self.student_name