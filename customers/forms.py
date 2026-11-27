from django import forms
from .models import Customer


class CustomerForm(forms.ModelForm):

    class Meta:
        model = Customer

        fields = [
            'name',
            'phone',
            'email',
            'address',
            'city',
            'state',
            'pincode',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter customer full name',
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number',
                'maxlength': '15',
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter email address',
            }),

            'address': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter complete address',
                'rows': 3,
            }),

            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter city',
            }),

            'state': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter state',
            }),

            'pincode': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter pincode',
                'maxlength': '10',
            }),
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if len(name) < 2:
            raise forms.ValidationError(
                'Customer name must contain at least 2 characters.'
            )

        return name

    def clean_phone(self):
        phone = self.cleaned_data['phone'].strip()

        if not phone.isdigit():
            raise forms.ValidationError(
                'Phone number should contain only digits.'
            )

        if len(phone) < 10 or len(phone) > 15:
            raise forms.ValidationError(
                'Phone number must contain between 10 and 15 digits.'
            )

        return phone

    def clean_pincode(self):
        pincode = self.cleaned_data['pincode'].strip()

        if pincode and not pincode.isdigit():
            raise forms.ValidationError(
                'Pincode should contain only numbers.'
            )

        if pincode and len(pincode) != 6:
            raise forms.ValidationError(
                'Pincode must contain exactly 6 digits.'
            )

        return pincode