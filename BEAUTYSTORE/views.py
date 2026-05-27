import razorpay
from django.conf import settings
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Product, Profile,Order,Review
from .forms import ProductForm, ProfileForm,ReviewForm

@login_required(login_url='login')
def home(request):

    products = Product.objects.all()

    search = request.GET.get('search')
    category = request.GET.get('category')

    if search:
        products = products.filter(name__icontains=search)

    if category:
        products = products.filter(category__iexact=category)

    return render(request, 'home.html', {
        'products': products,
        'search': search,
        'category': category,
    })

@login_required(login_url='login')
def product_detail(request, id):

    product = get_object_or_404(Product, id=id)

    reviews = Review.objects.filter(
        product=product
    ).order_by('-created_at')

    if request.method == 'POST':

        form = ReviewForm(request.POST)

        if form.is_valid():

            review = form.save(commit=False)
            review.user = request.user
            review.product = product
            review.save()

            return redirect('product_detail', id=product.id)

    else:

        form = ReviewForm()

    return render(request, 'product_detail.html', {
        'product': product,
        'reviews': reviews,
        'form': form
    })


def signup_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        user_type = request.POST.get('user_type')

        if User.objects.filter(username=username).exists():

            return render(request, 'signup.html', {
                'error': 'Username already exists. Please use another username.'
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        Profile.objects.create(
            user=user,
            user_type=user_type
        )

        login(request, user)

        if user_type == 'seller':
            return redirect('seller_dashboard')

        else:
            return redirect('buyer_dashboard')

    return render(request, 'signup.html')


def login_view(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            profile, created = Profile.objects.get_or_create(
                user=user,
                defaults={'user_type': 'buyer'}
            )

            login(request, user)

            if profile.user_type == 'seller':
                return redirect('seller_dashboard')

            else:
                return redirect('buyer_dashboard')

        return render(request, 'login.html', {
            'error': 'Invalid username or password.'
        })

    return render(request, 'login.html')


def logout_view(request):

    logout(request)

    return redirect('login')


@login_required(login_url='login')
def buyer_dashboard(request):

    products = Product.objects.all()

    return render(request, 'buyer_dashboard.html', {
        'products': products
    })


@login_required(login_url='login')
def seller_dashboard(request):

    products = Product.objects.filter(
        seller=request.user
    )

    orders = Order.objects.filter(
        product__seller=request.user
    )

    total_orders = orders.count()

    total_revenue = 0

    for order in orders:
        total_revenue += order.total_price

    return render(request, 'seller_dashboard.html', {
        'products': products,
        'total_orders': total_orders,
        'total_revenue': total_revenue,
    })


@login_required(login_url='login')
def add_product(request):

    if request.method == 'POST':

        form = ProductForm(request.POST, request.FILES)

        if form.is_valid():

            product = form.save(commit=False)

            product.seller = request.user

            product.save()

            return redirect('seller_dashboard')

    else:

        form = ProductForm()

    return render(request, 'add_product.html', {
        'form': form
    })


@login_required(login_url='login')
def add_to_cart(request, id):

    cart = request.session.get('cart', {})

    product_id = str(id)

    if product_id in cart:
        cart[product_id] += 1
    else:
        cart[product_id] = 1

    request.session['cart'] = cart

    return redirect('cart')


@login_required(login_url='login')
def add_to_wishlist(request, id):

    wishlist = request.session.get('wishlist', [])

    if id not in wishlist:

        wishlist.append(id)

    request.session['wishlist'] = wishlist

    return redirect('home')


@login_required(login_url='login')
def cart_view(request):

    cart = request.session.get('cart', {})

    cart_items = []
    total = 0

    for product_id, quantity in cart.items():

        product = get_object_or_404(Product, id=product_id)

        item_total = product.price * quantity

        total += item_total

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'item_total': item_total
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })


@login_required(login_url='login')
def wishlist_view(request):

    wishlist = request.session.get('wishlist', [])

    products = Product.objects.filter(id__in=wishlist)

    return render(request, 'wishlist.html', {
        'products': products
    })

@login_required(login_url='login')
def remove_from_cart(request, id):

    cart = request.session.get('cart', {})

    product_id = str(id)

    if product_id in cart:
        del cart[product_id]

    request.session['cart'] = cart

    return redirect('cart')



@login_required(login_url='login')
def remove_from_wishlist(request, id):

    wishlist = request.session.get('wishlist', [])

    if id in wishlist:

        wishlist.remove(id)

    request.session['wishlist'] = wishlist

    return redirect('wishlist')


@login_required(login_url='login')
def edit_product(request, id):

    product = get_object_or_404(Product, id=id)

    form = ProductForm(
        request.POST or None,
        request.FILES or None,
        instance=product
    )

    if form.is_valid():

        form.save()

        return redirect('seller_dashboard')

    return render(request, 'edit_product.html', {
        'form': form
    })


@login_required(login_url='login')
def delete_product(request, id):

    product = get_object_or_404(Product, id=id)

    product.delete()

    return redirect('seller_dashboard')


@login_required(login_url='login')
def checkout(request):

    cart = request.session.get('cart', {})

    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, id=product_id)
        total += product.price * quantity

    amount = int(total * 100)

    client = razorpay.Client(auth=(
        settings.RAZORPAY_KEY_ID,
        settings.RAZORPAY_KEY_SECRET
    ))

    payment = client.order.create({
        'amount': amount,
        'currency': 'INR',
        'payment_capture': '1'
    })

    context = {
        'payment': payment,
        'total': total,
        'razorpay_key': settings.RAZORPAY_KEY_ID
    }

    return render(request, 'checkout.html', context)
@login_required(login_url='login')
def payment_success(request):

    cart = request.session.get('cart', {})

    for product_id, quantity in cart.items():

        product = get_object_or_404(Product, id=product_id)

        total_price = product.price * quantity

        Order.objects.create(
            buyer=request.user,
            product=product,
            quantity=quantity,
            total_price=total_price
        )

    request.session['cart'] = {}

    return render(request, 'payment_success.html')

@login_required(login_url='login')
def my_orders(request):

    orders = Order.objects.filter(
        buyer=request.user
    ).order_by('-created_at')

    return render(request, 'my_orders.html', {
        'orders': orders
    })
    
@login_required(login_url='login')
def seller_orders(request):

    orders = Order.objects.filter(
        product__seller=request.user
    ).order_by('-created_at')

    return render(request, 'seller_orders.html', {
        'orders': orders
    })
@login_required(login_url='login')
def increase_quantity(request, id):

    cart = request.session.get('cart', {})
    product_id = str(id)

    if product_id in cart:
        cart[product_id] += 1

    request.session['cart'] = cart
    return redirect('cart')


@login_required(login_url='login')
def decrease_quantity(request, id):

    cart = request.session.get('cart', {})
    product_id = str(id)

    if product_id in cart:
        cart[product_id] -= 1

        if cart[product_id] <= 0:
            del cart[product_id]

    request.session['cart'] = cart
    return redirect('cart')

@login_required(login_url='login')
def profile_view(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():

            form.save()

            return redirect('profile')

    else:

        form = ProfileForm(instance=profile)

    return render(request, 'profile.html', {
        'form': form,
        'profile': profile
    })

@login_required(login_url='login')
def delete_review(request, id):

    review = get_object_or_404(
        Review,
        id=id,
        user=request.user
    )

    product_id = review.product.id

    review.delete()

    return redirect('product_detail', id=product_id)

@login_required(login_url='login')
def select_role(request):

    profile, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={'user_type': 'buyer'}
    )

    if request.method == 'POST':
        user_type = request.POST.get('user_type')
        profile.user_type = user_type
        profile.save()

        if user_type == 'seller':
            return redirect('seller_dashboard')
        else:
            return redirect('buyer_dashboard')

    return render(request, 'select_role.html')

