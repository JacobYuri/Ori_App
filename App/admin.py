from django.contrib import admin

# Register your models here.
from .models import User, Product,CustomerFeedback

admin.site.register(User)
admin.site.register(Product)
admin.site.register(CustomerFeedback)
