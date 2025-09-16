
from django import forms
from django.contrib.auth.forms import ReadOnlyPasswordHashField
from .models import User, Product

from django import forms
from .models import User

class UserCreationForm(forms.ModelForm):
    """Form for creating new users with password confirmation and Bootstrap styling."""

    password1 = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Enter password"})
    )
    password2 = forms.CharField(
        label="Confirm Password",
        widget=forms.PasswordInput(attrs={"class": "form-control", "placeholder": "Confirm password"})
    )

    class Meta:
        model = User
        fields = ("email", "name", "profile_picture", "mobile", "date_of_birth", "employment_status")
        widgets = {
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "Enter email"}),
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Full Name"}),
            "mobile": forms.TextInput(attrs={"class": "form-control", "placeholder": "Mobile number"}),
            "date_of_birth": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "profile_picture": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "employment_status": forms.Select(attrs={"class": "form-select"}),  # dropdown select
        }

    def clean_password2(self):
        """Ensure both password fields match."""
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords do not match.")
        return password2

    def save(self, commit=True):
        """Save hashed password."""
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        if commit:
            user.save()
        return user




class ProductForm(forms.ModelForm):
    DOB_Conf = forms.DateField(
        widget=forms.DateInput(
            attrs={'type': 'date', 'class': 'form-control', 'placeholder': 'Confirm your DOB'}
        ),
        label="Confirm Your Date of Birth"
    )

    class Meta:
        model = Product
        fields = ['Contact_descr', 'coffin_no', 'Price_range', 'DOB_Conf']
        widgets = {
            'Contact_descr': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Phone Number'}),
            'coffin_no': forms.NumberInput(attrs={'class': 'form-control'}),
            'Price_range': forms.RadioSelect(),
        }
class ProductApprovalForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['is_approved']
        widgets = {
            'is_approved': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

from django import forms
from .models import CustomerFeedback

class CustomerFeedbackForm(forms.ModelForm):
    class Meta:
        model = CustomerFeedback
        fields = ["feedback_text", "rating"]

        widgets = {
            "feedback_text": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Write your feedback here..."
                }
            ),
            "rating": forms.Select(
                attrs={"class": "form-select"}
            ),
        }
        labels = {
            "feedback_text": "Your Feedback",
            "rating": "Rating",
        }
