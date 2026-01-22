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
    project_name = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Project Name (Optional)'}),
        label="Project Name",
        required=False,
        help_text="Custom Project Name for the report (Defaults to Repository name if empty)"
    )
    valid_user = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter users separated by comma', 'id': 'valid_user_input'}),
        label="Valid Users",
        required=False,
        help_text="Enter multiple users separated by commas (e.g., John, Jane, Bob)"
    )
    start_date = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label="From Date"
    )
    end_date = forms.DateField(
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        label="To Date"
    )
