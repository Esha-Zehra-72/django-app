from django.shortcuts import render, redirect, get_object_or_404
from .models import Product


# READ - show all products
def product_list(request):
    products = Product.objects.all()

    return render(
        request,
        'products/product_list.html',
        {'products': products}
    )


# CREATE - add product
def product_create(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        quantity = request.POST.get('quantity')

        Product.objects.create(
            name=name,
            description=description,
            price=price,
            quantity=quantity
        )

        return redirect('product_list')

    return render(request, 'products/product_form.html')


# UPDATE - edit product
def product_update(request, id):

    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.name = request.POST.get('name')
        product.description = request.POST.get('description')
        product.price = request.POST.get('price')
        product.quantity = request.POST.get('quantity')

        product.save()

        return redirect('product_list')

    return render(
        request,
        'products/product_form.html',
        {'product': product}
    )


# DELETE - delete product
def product_delete(request, id):

    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(
        request,
        'products/product_confirm_delete.html',
        {'product': product}
    )
    

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import Product
from .serializers import ProductSerializer


class ProductListCreateAPI(APIView):

    def get(self, request):
        products = Product.objects.all()

        serializer = ProductSerializer(products, many=True)

        return Response(serializer.data)


    def post(self, request):
        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class ProductDetailAPI(APIView):

    def get_product(self, pk):

        try:
            return Product.objects.get(pk=pk)

        except Product.DoesNotExist:
            return None


    def get(self, request, pk):

        product = self.get_product(pk)

        if product is None:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProductSerializer(product)

        return Response(serializer.data)


    def put(self, request, pk):

        product = self.get_product(pk)

        if product is None:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = ProductSerializer(
            product,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


    def delete(self, request, pk):

        product = self.get_product(pk)

        if product is None:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        product.delete()

        return Response(
            {"message": "Product deleted successfully"},
            status=status.HTTP_204_NO_CONTENT
        )