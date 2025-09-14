from django import forms
from.models import Comment, Elan

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["comment"]

class ElanForm(forms.ModelForm):
    class Meta:
        model = Elan
        fields = "__all__"