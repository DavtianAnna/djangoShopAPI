from rest_framework import serializers
from .models import BaseCategory, CategoryType, Product, ProductImage, Parameter

from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password

class BaseCategorySerializer(serializers.ModelSerializer):

    class  Meta:
        model = BaseCategory
        fields = '__all__'
        
class CategoryTypeSerializer(serializers.ModelSerializer):

    class  Meta:
        model = CategoryType
        fields = '__all__'

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'order']

class ParameterSerializer(serializers.ModelSerializer):
    product_name = serializers.StringRelatedField(source='product', read_only=True)

    class Meta:
        model = Parameter
        fields = ('id', 'product', 'product_name', 'screen', 'cpu', 'ssd', 'ram', 'camera', 'gpu')

class ProductSerializer(serializers.ModelSerializer):
    images = ProductImageSerializer(many=True, read_only=True)
    parameters = ParameterSerializer(many=True, read_only=True)
    final_price = serializers.SerializerMethodField()

    def get_final_price(self, obj):
        return obj.final_price()

    class Meta:
        model = Product
        fields = [
            'id', 'category_type', 'product_name', 'description', 
            'price', 'discount', 'color', 'final_price', 'images', 'parameters'
        ]

# ________________________________________________________________________________________________

