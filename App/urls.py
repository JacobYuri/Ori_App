from django.urls import path
from . import views

app_name='App'
urlpatterns= [
	path('', views.user_login, name="user_login"),
	path('CustormerDashboard/', views.CustormerDashboard, name="CustormerDashboard"),
	path('AdminDashboard/', views.AdminDashboard, name="AdminDashboard"),
	path('create_user/', views.create_user, name="create_user"),
	path('logout/', views.user_logout, name='logout'),
	path('admin_product_detail<uuid:pk>/', views.admin_product_detail, name='admin_product_detail'),
	path('all_custormer_user_view/', views.all_custormer_user_view, name='all_custormer_user_view'),
	path('customer_profile/', views.customer_profile, name='customer_profile'),
	path('Admin_customer_profile<uuid:pk>/', views.Admin_customer_profile, name='Admin_customer_profile'),
	path('give_feedback/', views.give_feedback, name='give_feedback'),
	path('Admin_custormer_feedback/', views.Admin_custormer_feedback, name='Admin_custormer_feedback'),
	
]

