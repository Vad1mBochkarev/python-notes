from django import forms
from django.contrib.auth import get_user_model
from blog.models import Post

User = get_user_model()

class UserEditForm(forms.ModelForm):
    class Meta:
        model = User 
        fields = ('first_name', 'last_name', 'username', 'email')


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        exclude = ('author',)
        widgets = {
            'pub_date': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={'type': 'datetime-local'},
            ),
        }