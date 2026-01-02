from rest_framework.generics import ListCreateAPIView
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django.shortcuts import render
from users.models import Product
from users.serializers import ProductSerializer
from users.permissions import IsAdminOrReadOnly
class ProductListCreateView(ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticatedOrReadOnly, IsAdminOrReadOnly]
def product_page(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})
