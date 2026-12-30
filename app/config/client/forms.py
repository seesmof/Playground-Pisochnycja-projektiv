from django import forms


class BirthDateInputForm(forms.Form):
    birth_date = forms.DateField(
        required=True,
        label="Дата вашого народження",
        widget=forms.DateInput(attrs={"type": "date"}),
    )
