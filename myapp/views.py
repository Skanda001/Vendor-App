from django.shortcuts import render, get_object_or_404, reverse,redirect
from .models import Product, OrderDetail
import razorpay
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse, HttpResponseNotFound
import json
from django.db.models import Sum
import datetime
from .forms import ProductForm,UserRegistrationForm

# Create your views here.
def index(request):
    products = Product.objects.all()
    return render(request, 'myapp/index.html', {'products': products})


def detail(request, id):
    product = Product.objects.get(id=id)
    razorpay_publishable_key = settings.RAZORPAY_KEY_ID
    return render(request, 'myapp/detail.html', {
        'product': product,
        'razorpay_publishable_key': razorpay_publishable_key
    })


@csrf_exempt
def create_checkout_session(request, id):
    data = json.loads(request.body)
    product = Product.objects.get(id=id)

    client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

    order_data = {
        "amount": int(product.price * 100),   # paisa
        "currency": "INR",
        "payment_capture": 1
    }

    payment = client.order.create(data=order_data)

    order = OrderDetail()
    order.user = request.user
    order.customer_email = request.user.email
    order.product = product
    order.razorpay_payment_intent = payment['id']
    order.amount = product.price
    order.save()

    return JsonResponse({
        "order_id": payment["id"],
        "amount": payment["amount"],
        "currency": payment["currency"]
    })


def payment(request):
    return render(request, 'myapp/payment.html')


def payment_success_view(request):
    order_id = request.GET.get('order_id')

    if not order_id:
        return render(request, 'myapp/failed.html')

    try:
        order = OrderDetail.objects.get(razorpay_payment_intent=order_id)
        order.has_paid = True
        order.save()

        # updating sales stats for product
        product = Product.objects.get(id=order.product.id)
        product.total_sales_amount = product.total_sales_amount + int(product.price)
        product.total_sales = product.total_sales + 1
        product.save()

        return render(request, 'myapp/payment_success.html', {'order': order})

    except OrderDetail.DoesNotExist:
        return render(request, 'myapp/failed.html')

def payment_failed_view(request):
    return render(request, 'myapp/failed.html')

def create_product(request):
    if request.method == 'POST':
        product_form = ProductForm(request.POST, request.FILES)
        if product_form.is_valid():
            product = product_form.save(commit=False)
            product.seller = request.user
            product.save()
            return redirect('index')

    product_form = ProductForm()
    return render(request, 'myapp/create_product.html', {'product_form': product_form})

def product_edit(request,id):
    product = Product.objects.get(id=id)
    if product.seller != request.user:
        return redirect('invalid')
    product_form = ProductForm(request.POST or None, request.FILES or None,instance=product)
    if request.method=='POST':
        if product_form.is_valid():
            product_form.save()
            return redirect('index')
    return render(request, 'myapp/product_edit.html', {'product_form': product_form,'product':product})

def product_delete(request, id):
    product = Product.objects.get(id=id)
    if product.seller != request.user:
        return redirect('invalid')
    if request.method == 'POST':
        product.delete()
        return redirect('index')
    return render(request, 'myapp/delete.html', {'product': product})

def dashboard(request):
    products = Product.objects.filter(seller=request.user)

    for product in products:
        paid_orders = OrderDetail.objects.filter(product=product, has_paid=True)
        product.total_sales = paid_orders.count()
        product.total_sales_amount = sum(order.amount for order in paid_orders)

    return render(request, 'myapp/dashboard.html', {'products': products})
def register(request):
    if request.method == 'POST':
        user_form = UserRegistrationForm(request.POST)
        new_user = user_form.save(commit=False)
        new_user.set_password(user_form.cleaned_data['password'])
        new_user.save()
        return redirect('index')
    user_form = UserRegistrationForm()
    return render(request, 'myapp/register.html', {'user_form': user_form})

def invalid(request):
    return render(request, 'myapp/invalid.html')

def my_purchases(request):
    orders = OrderDetail.objects.filter(user=request.user, has_paid=True)
    return render(request, 'myapp/purchases.html', {'orders': orders})

from django.db.models import Sum
import datetime

def sales(request):
    orders = OrderDetail.objects.filter(product__seller=request.user, has_paid=True)

    # cumulative / all-time total
    total_sales = orders.aggregate(Sum('amount'))

    # yearly
    last_year = datetime.date.today() - datetime.timedelta(days=365)
    yearly_sales = orders.filter(created_on__date__gt=last_year).aggregate(Sum('amount'))

    # monthly
    last_month = datetime.date.today() - datetime.timedelta(days=30)
    monthly_sales = orders.filter(created_on__date__gt=last_month).aggregate(Sum('amount'))

    # weekly
    last_week = datetime.date.today() - datetime.timedelta(days=7)
    weekly_sales = orders.filter(created_on__date__gt=last_week).aggregate(Sum('amount'))

    # daily total (today)
    today = datetime.date.today()
    daily_sales = orders.filter(created_on__date=today).aggregate(Sum('amount'))

    # per-product totals
    products = Product.objects.filter(seller=request.user)
    for product in products:
        product_sales = orders.filter(product=product)

        product.daily_sum = product_sales.count()
        product.cumulative_sum = product_sales.aggregate(Sum('amount'))['amount__sum'] or 0

    return render(request, 'myapp/sales.html', {
        'total_sales': total_sales,
        'yearly_sales': yearly_sales,
        'monthly_sales': monthly_sales,
        'weekly_sales': weekly_sales,
        'daily_sales': daily_sales,
        'products': products
    })

def orders(request):
    orders = OrderDetail.objects.filter(product__seller=request.user, has_paid=True)
    return render(request, 'myapp/orders.html', {'orders': orders})