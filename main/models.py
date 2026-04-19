from django.db import models
from decimal import Decimal
from django.core.validators import MaxValueValidator
# Create your models here.

class BaseCategory(models.Model):
    name = models.CharField('Category Name', max_length=100)

    def __str__(self):
        return self.name

class CategoryType(models.Model):
    base_category = models.ForeignKey(BaseCategory, on_delete=models.CASCADE, related_name='types')
    brand_name = models.CharField('Brand Name', max_length=255)

    def __str__(self):
        return f"{self.base_category.name} ։ {self.brand_name}"

class Product(models.Model):
    COLOR_CHOICES = [
        ('red', 'Red'),
        ('blue', 'Blue'),
        ('black', 'Black'),
        ('white', 'White'),
        ('green', 'Green'),
        ('yellow', 'Yellow'),
        ('pink', 'Pink'),
    ]

    category_type = models.ForeignKey(CategoryType, on_delete=models.CASCADE, related_name='products')
    product_name = models.CharField('Product Name', max_length=255)
    description = models.TextField(blank=True)
    price = models.DecimalField('Original Price', max_digits=10, decimal_places=2)
    discount = models.PositiveIntegerField('Discount %', default=0, validators=[MaxValueValidator(100)])
    color = models.CharField(max_length=50, choices=COLOR_CHOICES, blank=True, default='')
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.product_name} ({self.color})"

    @property
    def final_price(self):
        if self.discount > 0:
            return self.price * (Decimal(1) - (Decimal(self.discount) / Decimal(100)))
        return self.price
    
class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')    
    image = models.ImageField(upload_to='product_img', blank=True, null=True, default='defaults/no_image.png')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.product.product_name} - Image {self.order}"

class Parameter(models.Model):
    product = models.OneToOneField(Product,related_name='parameters', on_delete=models.CASCADE)

    screen = models.CharField(max_length=100, blank=True)
    cpu = models.CharField(max_length=100, blank=True)
    ssd = models.CharField(max_length=100, blank=True)
    ram = models.CharField(max_length=100, blank=True)
    camera = models.CharField(max_length=100, blank=True)
    gpu = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f'{self.product.product_name} Parameters'
    



