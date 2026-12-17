from rest_framework import serializers
from .models import *


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'
        
        
class ReviewSerializers(serializers.Serializer):
    class Meta:
        model = Review
        fields = "title", "description"