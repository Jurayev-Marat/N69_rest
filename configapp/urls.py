from django.urls import path
from .views import CategoryListCreateAPI, SupplierListCreateAPI, ProductListCreateAPI

urlpatterns = [
    path('categories/', CategoryListCreateAPI.as_view(), name='category-list-create'),
    path('suppliers/', SupplierListCreateAPI.as_view(), name='supplier-list-create'),
    path('products/', ProductListCreateAPI.as_view(), name='product-list-create'),
]
