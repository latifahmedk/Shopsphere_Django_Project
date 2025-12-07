from django.shortcuts import render, redirect
from django.db.models import Q
from .models import ProductsModel, Category, CartModel


def cart_count(request):
    if not request.user.is_authenticated:
        return 0
    return CartModel.objects.filter(host=request.user).count()


def home(request):
    trend = False
    offer = False

    if 'q' in request.GET:
        q = request.GET['q']
        all_products = ProductsModel.objects.filter(
            Q(products_name__icontains=q) |
            Q(products_desc__icontains=q)
        )

    elif 'category_nav' in request.GET:
        cat = request.GET['category_nav']
        category = Category.objects.get(category_name=cat)
        all_products = ProductsModel.objects.filter(products_category=category)

    elif 'trending' in request.GET:
        all_products = ProductsModel.objects.filter(trending=True)
        trend = True

    elif 'offer' in request.GET:
        all_products = ProductsModel.objects.filter(offer=True)
        offer = True

    else:
        all_products = ProductsModel.objects.all()

    categories = Category.objects.all()

    return render(request, 'home.html', {
        'all_products': all_products,
        'all_categories': categories,
        'trend': trend,
        'offer': offer,
        'cart_count': cart_count(request)
    })


# ---------------- CART -------------------
def cart(request):
    if not request.user.is_authenticated:
        return redirect('login_')

    items = CartModel.objects.filter(host=request.user)
    total = sum([i.totalprice for i in items])

    return render(request, 'cart.html', {
        'cartproducts': items,
        'TA': total,
        'cart': True,
        'cart_count': cart_count(request)
    })


def addtocart(request, pk):
    if not request.user.is_authenticated:
        return redirect('login_')

    product = ProductsModel.objects.get(id=pk)
    cart_item, created = CartModel.objects.get_or_create(
        product=product,
        host=request.user
    )

    if not created:
        cart_item.quantity += 1
    cart_item.save()

    return redirect('cart')


def increase(request, pk):
    item = CartModel.objects.get(id=pk, host=request.user)
    item.quantity += 1
    item.save()
    return redirect('cart')


def decrease(request, pk):
    item = CartModel.objects.get(id=pk, host=request.user)
    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()
    return redirect('cart')


def remove(request, pk):
    item=CartModel.objects.get(id=pk, host=request.user)
    item.delete()
    return redirect('cart')


# ----------------- ADD PRODUCT ------------------------
def add_products(request):
    categories = Category.objects.all()

    if request.method == 'POST':
        cat = Category.objects.get(category_name=request.POST['category'])
        ProductsModel.objects.create(
            products_category=cat,
            products_name=request.POST['product_name'],
            products_desc=request.POST['product_desc'],
            products_price=request.POST['product_price'],
            products_image=request.FILES.get('product_image', 'Default.jpg')
        )
        return redirect('home')

    return render(request, 'add_products.html', {'all_categories': categories})
