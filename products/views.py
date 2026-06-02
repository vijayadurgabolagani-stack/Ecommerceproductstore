from django.shortcuts import render, redirect
from .models import Product
from .forms import ProductForm

# 🔹 HTML VIEWS (existing)
def home(request):
    products = Product.objects.all()

    return render(request, 'products/home.html', {
        'products': products
    })


def add_product_view(request):

    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/')

    else:
        form = ProductForm()

    return render(
        request,
        'products/add_product.html',
        {'form': form}
    )


# 🔥 API PART STARTS HERE
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ProductSerializer


@api_view(['GET', 'POST'])
def product_api(request):

    # 👉 GET → all products
    if request.method == 'GET':
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    # 👉 POST → create product
    elif request.method == 'POST':
        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Product created 🔥"})

        return Response(serializer.errors)
@api_view(['GET', 'PUT', 'DELETE'])
def product_detail_api(request, id):

    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"})

    # 👉 GET single product
    if request.method == 'GET':
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    # 👉 UPDATE product
    elif request.method == 'PUT':
        serializer = ProductSerializer(product, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Product updated 🔥"})

        return Response(serializer.errors)

    # 👉 DELETE product
    elif request.method == 'DELETE':
        product.delete()
        return Response({"message": "Product deleted successfully"})
