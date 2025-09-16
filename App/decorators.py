from django.contrib.auth.decorators import user_passes_test

# Check if user is a customer
def customer_required(view_func):
    decorated_view_func = user_passes_test(
        lambda u: u.is_authenticated and getattr(u, "is_cus", False),
        login_url="App:user_login"   # where to redirect if not allowed
    )(view_func)
    return decorated_view_func

# Check if user is an admin (superuser)
def admin_required(view_func):
    decorated_view_func = user_passes_test(
        lambda u: u.is_authenticated and u.is_superuser,
        login_url="App:user_login"
    )(view_func)
    return decorated_view_func
