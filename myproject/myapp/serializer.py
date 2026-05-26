from rest_framework import serializers
from .models import student_DRF 
class student_DRFSerializer(serializers.ModelSerializer):
    class Meta:
        model = student_DRF
        fields = '__all__'
