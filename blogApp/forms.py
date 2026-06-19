from django import forms
from .models import *
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm

class SignupForm(UserCreationForm):
    class Meta:
        model = BlogUserModel
        fields = ['username','email','password1','password2','user_type']

class loginForm(AuthenticationForm):
    pass

class AuthorProfileForm(forms.ModelForm):
    class Meta:
        model= AuthorProfileModel
        fields= "__all__"
        exclude = ['user']
        widegts={
            'dob':forms.DateInput(attrs={'type':'date'})
        }

class viewerProfileForm(forms.ModelForm):
    class Meta:
        model= ViewerProfileModel
        fields= "__all__"
        exclude = ['user']
        widegts={
            'dob':forms.DateInput(attrs={'type':'date'})
        }

    
class categoryForm(forms.ModelForm):
    class Meta:
        model = CategoryModel
        fields="__all__"

class PostForm(forms.ModelForm):
    class Meta:
        model = PostModel
        fields="__all__"
        exclude = ['author']


class CommentForm(forms.ModelForm):
    class Meta:
        model = CommentModel
        fields="__all__"
        exclude = ['commentor','post']




    