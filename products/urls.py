from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-product/', views.add_product_view, name='add_product'),
    path('api/products/', views.product_api, name='product_api'),
    path('api/products/<int:id>/', views.product_detail_api),
]
