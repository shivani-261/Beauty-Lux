from django.urls import path
from . import views

urlpatterns = [
  path('', views.home, name='home'),
  path('product/<int:id>/', views.product_detail, name='product_detail'),
  path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
  path('add-to-wishlist/<int:id>/', views.add_to_wishlist, name='add_to_wishlist'),
  path('cart/', views.cart_view, name='cart'),
  path('wishlist/', views.wishlist_view, name='wishlist'),
  path('remove-cart/<int:id>/', views.remove_from_cart, name='remove_from_cart'),
  path('remove-wishlist/<int:id>/', views.remove_from_wishlist, name='remove_from_wishlist'),
  path('signup/', views.signup_view, name='signup'),
  path('buyer-dashboard/', views.buyer_dashboard, name='buyer_dashboard'),
  path('seller-dashboard/', views.seller_dashboard, name='seller_dashboard'),
  path('add-product/', views.add_product, name='add_product'), 
  path('login/', views.login_view, name='login'),
  path('logout/', views.logout_view, name='logout'),
  path('edit-product/<int:id>/', views.edit_product, name='edit_product'),
  path('delete-product/<int:id>/', views.delete_product, name='delete_product'),
  path('checkout/', views.checkout, name='checkout'),
  path('payment-success/', views.payment_success, name='payment_success'),
  path('my-orders/', views.my_orders, name='my_orders'),
  path('seller-orders/', views.seller_orders, name='seller_orders'),
  path('increase-quantity/<int:id>/', views.increase_quantity, name='increase_quantity'),
  path('decrease-quantity/<int:id>/', views.decrease_quantity, name='decrease_quantity'), 
  path('profile/', views.profile_view, name='profile'), 
  path('delete-review/<int:id>/',views.delete_review, name='delete_review'),
  path('select-role/', views.select_role, name='select_role'),
  ]

