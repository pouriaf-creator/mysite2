from django import forms
from website.models import Contact, NewsLetter

class NameForm(forms.Form):
    name = forms.CharField(max_length=225)
    email = forms.EmailField()
    subject = forms.CharField(max_length=225)
    message = forms.CharField(widget=forms.Textarea)
    
    
class ContactForm(forms.ModelForm):
    subject = forms.CharField(required=False)

    class Meta:
        model = Contact
        fields = '__all__'
        
        
        
class NewsletterForm(forms.ModelForm):
    
    class Meta:
        model = NewsLetter
        fields = '__all__'
