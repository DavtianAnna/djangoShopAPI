from rest_framework import viewsets
from .models import BaseCategory, CategoryType, Product, Parameter
from .serializers import BaseCategorySerializer, CategoryTypeSerializer, ProductSerializer, ParameterSerializer


class BaseCategoryViewSet(viewsets.ModelViewSet):
    queryset = BaseCategory.objects.prefetch_related('types')
    serializer_class = BaseCategorySerializer

class CategoryTypeViewSet(viewsets.ModelViewSet):
    queryset = CategoryType.objects.select_related('base_category')    
    serializer_class = CategoryTypeSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related('category_type').prefetch_related('images', 'parameters')
    serializer_class = ProductSerializer

class ParameterViewSet(viewsets.ModelViewSet):
    queryset = Parameter.objects.select_related('product')
    serializer_class = ParameterSerializer

    
    
