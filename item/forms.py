from django import forms

from .models import Item

INPUT_CLASSES = 'form-control'

class NewItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ('category', 'name', 'description', 'price', 'image',)
        widgets = {
            'category': forms.Select(attrs={ 'class': 'form-select' }),
            'name': forms.TextInput(attrs={
                'class': INPUT_CLASSES,
                'placeholder': 'Item name'
            }),
            'description': forms.Textarea(attrs={
                'class': INPUT_CLASSES,
                'rows': 4,
                'placeholder': 'Describe your item'
            }),
            'price': forms.TextInput(attrs={
                'class': INPUT_CLASSES,
                'placeholder': 'Optional price'
            }),
            'image': forms.FileInput(attrs={
                'class': 'form-control'
            })
        }

class EditItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ('name', 'description', 'price', 'image', 'is_sold')
        widgets = {
            'name': forms.TextInput(attrs={ 'class': INPUT_CLASSES }),
            'description': forms.Textarea(attrs={ 'class': INPUT_CLASSES, 'rows': 4 }),
            'price': forms.TextInput(attrs={ 'class': INPUT_CLASSES }),
            'image': forms.FileInput(attrs={ 'class': 'form-control' })
        }