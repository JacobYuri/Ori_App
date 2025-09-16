from django.db import models
import uuid
from django.db import models
from django.conf import settings

from taggit.managers import TaggableManager
from django import forms
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
import uuid
from django.db import models


import uuid
from django.db import models
from django.contrib.auth.models import (
    AbstractBaseUser, BaseUserManager, PermissionsMixin
)


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Users must have an email address")
        email = self.normalize_email(email)
        extra_fields.setdefault("is_staff", False)      # normal user by default
        extra_fields.setdefault("is_superuser", False)  # normal user by default
        extra_fields.setdefault("is_cus", True)

        user = self.model(email=email, **extra_fields)
        user.set_password(password)  # hash password
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_cus", False)


        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(email, password, **extra_fields)


from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
import uuid
class User(AbstractBaseUser, PermissionsMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=150)
    date_of_birth = models.DateField(blank=True, null=True)
    mobile = models.CharField(max_length=11, blank=True, null=True)
    email = models.EmailField(unique=True)
    joining_date = models.DateField(auto_now_add=True)

    # Profile picture
    profile_picture = models.ImageField(
        upload_to="profile_pics/",
        blank=True,
        null=True,
        default="profile_pics/default.png"
    )

    # Employment status
    EMPLOYMENT_CHOICES = [
        ("employed", "Employed"),
        ("unemployed", "Unemployed"),
    ]
    employment_status = models.CharField(
        max_length=20,
        choices=EMPLOYMENT_CHOICES,
        default="unemployed"
    )

    # Django standard fields
    is_staff = models.BooleanField(default=True)  
    is_cus = models.BooleanField(default=True)    
    is_active = models.BooleanField(default=True) 

    objects = CustomUserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name"]

    class Meta:
        ordering = ["joining_date", "name"]

    def __str__(self):
        return self.name


from django.utils import timezone

class Product(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="products")

    Contact_descr = models.CharField(max_length=11, blank=True, null=True)
    Price_range = models.IntegerField(default=0)
    time = models.TimeField(auto_now_add=True, null=True)
    date = models.DateField(auto_now_add=True, null=True)
    DOB_Conf = models.DateField(null=True, editable=True)
    coffin_no = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    is_approved = models.BooleanField(default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)  # <-- new field

    def __str__(self):
        return f"{self.user.name} - {self.Contact_descr}"
    
    def time_remaining_for_call(self):
        """Return remaining time in seconds until 1 hour has passed since creation."""
        delta = timezone.now() - self.created_at
        remaining_seconds = 3600 - delta.total_seconds()  # 1 hour = 3600 seconds
        return max(0, remaining_seconds)
    
    def is_call_ready(self):
        """Check if the 1 hour countdown has finished."""
        return self.time_remaining_for_call() == 0




#form
from django import forms
from django.contrib.auth.forms import ReadOnlyPasswordHashField


class UserCreationForm(forms.ModelForm):
    """Form for creating new users with password confirmation."""
    password1 = forms.CharField(label="Password", widget=forms.PasswordInput)
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ("email", "name", "mobile", "date_of_birth")
        widgets = {
            "date_of_birth": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }

    def clean_password2(self):
        """Check that the two password entries match."""
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords don’t match.")
        return password2

    def save(self, commit=True):
        """Save hashed password."""
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user


class CustomerFeedback(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name="feedbacks"
    )
    feedback_text = models.TextField()
    rating = models.PositiveSmallIntegerField(
        choices=[(1, "⭐"), (2, "⭐⭐"), (3, "⭐⭐⭐"), (4, "⭐⭐⭐⭐"), (5, "⭐⭐⭐⭐⭐")],
        default=5
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Feedback from {self.user.name} ({self.rating}⭐)"
