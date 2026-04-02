from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name':    forms.TextInput(attrs={'class': 'f-input', 'placeholder': 'Your full name'}),
            'email':   forms.EmailInput(attrs={'class': 'f-input', 'placeholder': 'your@email.com'}),
            'subject': forms.TextInput(attrs={'class': 'f-input', 'placeholder': 'What is this about?'}),
            'message': forms.Textarea(attrs={'class': 'f-input f-textarea', 'rows': 6, 'placeholder': 'Your message...'}),
        }
