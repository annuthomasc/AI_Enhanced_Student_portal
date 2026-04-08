from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordResetForm, SetPasswordForm
from django.contrib.auth.models import User


class StudentForm(forms.ModelForm):
    hobbies = forms.MultipleChoiceField(
        choices=[
            ('reading', 'Reading'),
            ('sports', 'Sports'),
            ('music', 'Music'),
            ('traveling', 'Traveling'),
            ('crafting', 'Crafting'),
        ],
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'gender', 'dob', 'email', 'phone', 'country', 'state', 'city', 'hobbies', 'avatar']

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['name', 'email', 'subject', 'message']


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].label = 'Email'
        self.fields['username'].widget = forms.TextInput(attrs={
            'placeholder': 'Enter your email',
        })
        self.fields['password'].widget = forms.PasswordInput(attrs={
            'placeholder': 'Enter your password',
        })

    class Meta:
        model = User
        fields = ['username', 'password']

class RequestPasswordForm(forms.Form):
    email = forms.EmailField(label='Email')

class PasswordResetRequestForm(PasswordResetForm):
    pass

class SetNewPasswordForm(PasswordResetForm):
    new_password1 = forms.CharField(label='New Password', widget=forms.PasswordInput)
    new_password2 = forms.CharField(label='Confirm New Password', widget=forms.PasswordInput)

class EditProfileForm(forms.ModelForm):
    hobbies = forms.MultipleChoiceField(
        choices=[
            ('reading', 'Reading'),
            ('sports', 'Sports'),
            ('music', 'Music'),
            ('traveling', 'Traveling'),
            ('crafting', 'Crafting'),
        ],
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = Student
        fields = ['first_name', 'last_name', 'gender', 'dob', 'email', 'phone', 'country', 'state', 'city', 'hobbies', 'avatar']

class CourseSelectionForm(forms.Form):
    course = forms.ModelChoiceField(queryset=Course.objects.all())

class StudentCourseForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = ['course']

