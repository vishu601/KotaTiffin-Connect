from django import forms
from django.contrib.auth.models import User

class SimpleStudentRegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'w-full bg-white border border-slate-200 text-sm px-4 py-2.5 rounded-xl focus:outline-hidden focus:border-orange-500 focus:ring-2 focus:ring-orange-100 transition-all'
    }), label="Password")
    
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'w-full bg-white border border-slate-200 text-sm px-4 py-2.5 rounded-xl focus:outline-hidden focus:border-orange-500 focus:ring-2 focus:ring-orange-100 transition-all'
    }), label="Confirm Password")

    class Meta:
        model = User
        fields = ['username']
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'w-full bg-white border border-slate-200 text-sm px-4 py-2.5 rounded-xl focus:outline-hidden focus:border-orange-500 focus:ring-2 focus:ring-orange-100 transition-all'
            })
        }

    # Dono password match ho rahe hain ya nahi check karne ke liye
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Dono password match nahi ho rahe hain bhai!")