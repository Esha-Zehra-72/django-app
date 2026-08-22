from django.urls import path
from . import views


urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('create/', views.product_create, name='product_create'),
    path('update/<int:id>/', views.product_update, name='product_update'),
    path('delete/<int:id>/', views.product_delete, name='product_delete'),
    
    path(
        'api/',
        views.ProductListCreateAPI.as_view(),
        name='product-api'
    ),

    path(
        'api/<int:pk>/',
        views.ProductDetailAPI.as_view(),
        name='product-detail-api'
    ),
]


