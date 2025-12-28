from django import forms

class TimesheetForm(forms.Form):
    token = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'ghp_...'}),
        label="GitHub Token",
        help_text="Your Personal Access Token (not stored)"
    )
    repo = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'owner/repo'}),
        label="Repository",
        help_text="e.g. gupteshwar/nicpl_wms"
    )
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label="From Date"
    )
    end_date = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label="To Date"
    )
