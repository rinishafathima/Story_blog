from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Comment, ReaderStory
from .models import Story


# ------------------------
# USER REGISTRATION FORM
# ------------------------
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'placeholder': 'Email address',
        'class': 'form-control'
    }))
    username = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Username',
        'class': 'form-control'
    }))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder': 'Password',
        'class': 'form-control'
    }))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder': 'Confirm password',
        'class': 'form-control'
    }))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


# ------------------------
# COMMENT FORM
# ------------------------
class CommentForm(forms.ModelForm):
    text = forms.CharField(
        label='',
        widget=forms.Textarea(attrs={
            'rows': 3,
            'placeholder': 'Write a comment...',
            'class': 'form-control'
        })
    )

    class Meta:
        model = Comment
        fields = ['text']


# ------------------------
# READER STORY SUBMISSION FORM
# ------------------------
class ReaderStoryForm(forms.ModelForm):
    title = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Title of your story',
        'class': 'form-control'
    }))
    content = forms.CharField(widget=forms.Textarea(attrs={
        'placeholder': 'Share your experience or story here...',
        'rows': 6,
        'class': 'form-control'
    }))
    image = forms.ImageField(required=False)

    class Meta:
        model = ReaderStory
        fields = ['title', 'content', 'image']



class ReaderStoryForm(forms.ModelForm):
    class Meta:
        model = ReaderStory
        fields = ['title', 'content', 'image']
        widgets = {
                'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your story title...'}),
                'content': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Write your experience here...', 'rows': 6}),
                                }



class StoryForm(forms.ModelForm):
    class Meta:
        model = Story
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your story title...'
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your story here...',
                'rows': 6
            }),
        }