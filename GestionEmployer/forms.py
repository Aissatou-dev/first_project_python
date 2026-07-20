from django import forms
from .models import Employer
class EmployerForms(forms.ModelForm):
   class Meta:
      model= Employer
      fields= ['nomcomplet','adresse', 'email','password' ] # type: ignore
    