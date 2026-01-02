from django.urls import path
from users.views import ProductListCreateView, product_page

urlpatterns = [
    # API
    path('products/', ProductListCreateView.as_view(), name='product-list-create'),

    # Template
    path('products-page/', product_page),
]
