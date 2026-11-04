from rest_framework import serializers
from .models import Product

'''
1. class ProductSerializer
We're creating a Python class named ProductSerializer.
This will be responsible for converting and validating our Product data.

2. (serializers.ModelSerializer)
This means our class inherits from DRF's ModelSerializer.
'''

class ProductSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source="created_by.username") 
    class Meta:
        model = Product
        fields = "__all__"