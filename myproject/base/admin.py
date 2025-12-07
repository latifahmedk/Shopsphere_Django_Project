# from django.contrib import admin

# # Register your models here.

# from .models import ProductsModel,Category

# class ProductaAdminModel(admin.ModelAdmin):
#     list_display=['id','products_category','products_name',
#                   'products_desc','products_price','products_image']

# admin.site.register(ProductsModel,ProductaAdminModel)

# class CategoryAdminModel(admin.ModelAdmin):
#     list_display=['id','category_name']
    
# admin.site.register(Category,CategoryAdminModel)





from django.contrib import admin
from .models import ProductsModel, Category, CartModel

admin.site.register(Category)
admin.site.register(CartModel)

class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'products_category', 'products_name', 'products_price', 'trending', 'offer']

admin.site.register(ProductsModel, ProductAdmin)
