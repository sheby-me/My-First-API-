from rest_framework import serializers
from .models import Program, Student, Fee
class ProgramSerializers(serializers.ModelSerializer):
    class Meta:
        model = Program
        fields = '__all__'

class FeeSerializers(serializers.ModelSerializer):
    class Meta:
        model = Fee
        fields = '__all__'

class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'

