from django.shortcuts import render

from django.contrib.auth.decorators import login_required


import uuid
from django.shortcuts import render, redirect
from django.http import HttpResponse

from django import forms


from django import forms
from .models import User, Product,CustomerFeedback
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

from django.shortcuts import render, get_object_or_404, redirect
 
from .forms import ProductForm,UserCreationForm,ProductApprovalForm
from .decorators import customer_required, admin_required





def user_logout(request):
    logout(request)
    messages.warning(request, "Logged Out Successfully!")
    return redirect('App:user_login')



from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.shortcuts import render, redirect

def user_login(request):

    if request.method == 'POST':

        email = request.POST.get('email')  # change to 'email' if needed
        password = request.POST.get('password')

        # Authenticate user
        user = authenticate(request, email=email, password=password)

        if user is not None:  # successful authentication
            login(request, user)  # log the user in

            if user.is_superuser:
                print("!!!!!!!!!!!!!!!!! successful admin login !!!!!!!!!!!!!!!!!!")
                return redirect('App:AdminDashboard')

            elif getattr(user, "is_cus", False):  # make sure the field exists
                print("!!!!!!!!!!!!!!!!! successful customer login !!!!!!!!!!!!!!!!!!")
                return redirect('App:CustormerDashboard')

            else:
                messages.error(request, "Unauthorized account type")
                return redirect('App:user_login')

        else:  # authentication failed
            messages.error(request, "Invalid username or password")
            return redirect('App:user_login')

    # GET request → show login page
    return render(request, 'pages-sign-in.html')

#User Dashboard
@admin_required
def AdminDashboard(request):
    AdminDashboard='active'
    products=Product.objects.all()
    return render(request, "AdminTemplate/AdminUI.html", {"products": products,'AdminDashboard':AdminDashboard})#"created_at":created_at.created_at.isoformat()

def Admin_custormer_feedback(request):
    Admin_custormer_feedback='active'
    Feedbacks=CustomerFeedback.objects.all()

    return render(request, 'AdminTemplate/Customer_feedback.html',{'Feedbacks':Feedbacks,'Admin_custormer_feedback':Admin_custormer_feedback})

@admin_required
def create_user(request):
    create_user='active'
    if request.method == "POST":
        form = UserCreationForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("App:AdminDashboard")  # redirect to your user list view
    else:
        form = UserCreationForm()
    return render(request, "AdminTemplate/Account_creation.html", {"form": form,'create_user':create_user})

def Admin_customer_profile(request,pk):
    all_custormer_user_view='active'
    custormer_user=get_object_or_404(User, id=pk)
    products=Product.objects.filter(user=pk)
    print(custormer_user.name)
    custormer_profile='active'
    return render(request,'AdminTemplate/admin_usersProfile.html',{'C_P':custormer_profile,'custormer_user':custormer_user,'products':products,'all_custormer_user_view':all_custormer_user_view})

@admin_required
def all_custormer_user_view(request):
    all_custormer_user_view='active'
    users=User.objects.all()
    ctx={'users':users,'all_custormer_user_view':all_custormer_user_view}
    
    

    if request.method == "POST":
        print("attemtping request")
        pk = request.POST.get("pk")  # this will be your UUID
        custormer_user=get_object_or_404(User, id=pk)
        form = UserCreationForm(instance=custormer_user)
        ctx['form']=form
        action = request.POST.get("action")

        if action == "Enable":
            custormer_user.is_active=True
            custormer_user.save()

            print("account Enable")

        elif action == "Disable":
            custormer_user.is_active=False
            custormer_user.save()

            print("account Disable")

        # elif action == "delete":
        #     product.delete()
        #     print("Product deleted")
        #     return redirect("App:HomeView")  # or any page after deletion

        return redirect("App:all_custormer_user_view")  # reload page after approve/disapprove

    return render(request,'AdminTemplate/admin_all_users.html',ctx)
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync


@admin_required
def admin_product_detail(request,pk):
    AdminDashboard='active'
    product = get_object_or_404(Product, id=pk)
    products = Product.objects.filter(id=pk)
    form = ProductApprovalForm(instance=product)

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "approve":
            print('approving product')
            product.is_approved = True
            product.save()


        elif action == "disapprove":
            product.is_approved = False
            product.save()
            print("Product disapproved")
        elif action == "Deactivate":
            product.is_active = False
            product.save()
            print("Product Deactivate")
        elif action == "Activate":
            product.is_active = True
            product.save()
            print("Product Deactivate")


        elif action == "delete":
            product.delete()
            print("Product deleted")
            return redirect("App:AdminDashboard")  # or any page after deletion



        return redirect("App:admin_product_detail", pk=pk)  # reload page after approve/disapprove

    return render(request, "AdminTemplate/admin_prod_Det.html", {"products": products,'form':form,'AdminDashboard':AdminDashboard})

@customer_required
def CustormerDashboard(request):
    print(request.user.name)
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            dob_conf = form.cleaned_data['DOB_Conf']

            # Initialize attempts counter in session if not present
            if 'dob_attempts' not in request.session:
                request.session['dob_attempts'] = 0

            if dob_conf != request.user.date_of_birth:
                # Increment failed attempts
                request.session['dob_attempts'] += 1
                attempts_left = 3 - request.session['dob_attempts']
                messages.error(
                    request, 
                    f"Date of Birth does not match your account. Attempts left: {attempts_left}"
                )
                print("!!!!!!Date of Birth does not match your account.!!!!!!!!!")

                # Lock the user account if attempts exceed 3
                if request.session['dob_attempts'] >= 3:
                    request.user.is_active = False
                    request.user.save()
                    messages.error(request, "Your account has been locked due to multiple failed DOB attempts.")
                    return redirect("logout")  # redirect user to logout or a warning page

            else:
                # Reset DOB attempts on success
                request.session['dob_attempts'] = 0
                product = form.save(commit=False)
                product.user = request.user
                product.Price_range = form.cleaned_data.get("Price_range")
                product.save()

                return redirect("App:CustormerDashboard")

    else:
        form = ProductForm()

    price_choices = [
        (1000,'K1,000'),
        (2000,'K2,000'),
        (3000,'K3,000'),
        (4000,'K4,000'),
        (5000,'K5,000'),
        (10000,'K1000 - K10,000')
    ]
    products = Product.objects.filter(user=request.user, is_active=True)
    for product in products:
        created_at = get_object_or_404(Product, id=product.id)

    ctx = {
        "products": products,
        "price_choices": price_choices,
        "form": form,
        "home": "active"
    }

    if products:
        print("There are products")
        ctx['created_at'] = created_at.created_at.isoformat()
    else:
        print("There are no products")

    return render(request, "CustormerTemplate/CustomerUI.html", ctx)


@customer_required
def customer_profile(request):
    custormer_profile='active'
    products = Product.objects.filter(user=request.user).order_by("-date", "-time")

    return render(request,'CustormerTemplate/custormer_profile.html',{'C_P':custormer_profile,'products':products})

from django.shortcuts import render, redirect
from .forms import CustomerFeedbackForm

def give_feedback(request):
    give_feedback='active'
    if request.method == "POST":
        form = CustomerFeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user  # link feedback to logged-in user
            feedback.save()
            return redirect("App:customer_profile")  # change to your success URL
    else:
        form = CustomerFeedbackForm()

    return render(request, "CustormerTemplate/Customer_feedback.html", {"form": form,'give_feedback':give_feedback})
