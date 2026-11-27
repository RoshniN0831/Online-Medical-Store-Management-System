from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone

from .models import Medicine


class MedicineForm(forms.ModelForm):

    class Meta:
        model = Medicine

        fields = [
            'name',
            'generic_name',
            'category',
            'manufacturer',
            'batch_number',
            'purchase_price',
            'selling_price',
            'stock_quantity',
            'minimum_stock',
            'manufacture_date',
            'expiry_date',
            'description',
            'image',
        ]

        widgets = {

            'name': forms.TextInput(
                attrs={
                    'placeholder': 'e.g. Paracetamol 500mg',
                    'class': 'form-input',
                }
            ),

            'generic_name': forms.TextInput(
                attrs={
                    'placeholder': 'e.g. Paracetamol',
                    'class': 'form-input',
                }
            ),

            'category': forms.Select(
                attrs={
                    'class': 'form-input',
                }
            ),

            'manufacturer': forms.TextInput(
                attrs={
                    'placeholder': 'e.g. Cipla',
                    'class': 'form-input',
                }
            ),

            'batch_number': forms.TextInput(
                attrs={
                    'placeholder': 'e.g. BTH2026001',
                    'class': 'form-input',
                }
            ),

            'purchase_price': forms.NumberInput(
                attrs={
                    'placeholder': '0.00',
                    'class': 'form-input',
                    'step': '0.01',
                    'min': '0',
                }
            ),

            'selling_price': forms.NumberInput(
                attrs={
                    'placeholder': '0.00',
                    'class': 'form-input',
                    'step': '0.01',
                    'min': '0',
                }
            ),

            'stock_quantity': forms.NumberInput(
                attrs={
                    'placeholder': '0',
                    'class': 'form-input',
                    'min': '0',
                }
            ),

            'minimum_stock': forms.NumberInput(
                attrs={
                    'placeholder': '10',
                    'class': 'form-input',
                    'min': '0',
                }
            ),

            'manufacture_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-input',
                }
            ),

            'expiry_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-input',
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'placeholder': 'Enter additional medicine information...',
                    'class': 'form-input form-textarea',
                    'rows': 4,
                }
            ),

            'image': forms.ClearableFileInput(
                attrs={
                    'class': 'form-input file-input',
                    'accept': 'image/*',
                }
            ),
        }


    def clean_name(self):
        name = self.cleaned_data.get('name')

        if name:
            name = name.strip()

        return name


    def clean_batch_number(self):
        batch_number = self.cleaned_data.get('batch_number')

        if batch_number:
            batch_number = batch_number.strip()

        return batch_number


    def clean(self):
        cleaned_data = super().clean()

        purchase_price = cleaned_data.get(
            'purchase_price'
        )

        selling_price = cleaned_data.get(
            'selling_price'
        )

        manufacture_date = cleaned_data.get(
            'manufacture_date'
        )

        expiry_date = cleaned_data.get(
            'expiry_date'
        )


        # -----------------------------
        # PRICE VALIDATION
        # -----------------------------

        if (
            purchase_price is not None
            and selling_price is not None
        ):

            if purchase_price < 0:
                self.add_error(
                    'purchase_price',
                    'Purchase price cannot be negative.'
                )

            if selling_price < 0:
                self.add_error(
                    'selling_price',
                    'Selling price cannot be negative.'
                )

            if selling_price < purchase_price:
                self.add_error(
                    'selling_price',
                    'Selling price should not be lower than purchase price.'
                )


        # -----------------------------
        # DATE VALIDATION
        # -----------------------------

        today = timezone.localdate()

        if expiry_date:

            if expiry_date <= today:

                self.add_error(
                    'expiry_date',
                    'Expiry date must be in the future.'
                )


        if (
            manufacture_date
            and expiry_date
            and manufacture_date >= expiry_date
        ):

            self.add_error(
                'expiry_date',
                'Expiry date must be after the manufacture date.'
            )


        return cleaned_data