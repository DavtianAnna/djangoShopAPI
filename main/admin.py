from django.contrib import admin
from .models import BaseCategory, CategoryType, Product, ProductImage, Parameter
# Register your models here.

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra=1

class ParameterInline(admin.StackedInline):
    model = Parameter
    can_delete = False
    max_num = 1

@admin.register(Product)

class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'category_type', 'price', 'discount', 'get_final_price')
    list_filter = ('category_type', 'discount')
    search_fields = ('product_name', 'description')
    inlines = [ProductImageInline, ParameterInline]

    def get_final_price(self, obj):
        return obj.final_price()
    get_final_price.short_description = 'Final Price'

admin.site.register(BaseCategory)
admin.site.register(CategoryType)



