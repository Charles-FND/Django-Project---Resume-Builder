from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Resume, Experience, Education
from django.forms import inlineformset_factory
import re


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('email',)



class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        exclude = ('user',)
        widgets = {
            'summary': forms.Textarea(attrs={'rows':4}),
            'skills': forms.Textarea(attrs={'rows':2}),
            'address': forms.Textarea(attrs={'rows':2}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get('phone', '')
        # basic normalization: allow +, digits, spaces, hyphens
        if phone:
            if not re.match(r'^[\d\s\-\+\(\)]+$', phone):
                raise forms.ValidationError('Enter a valid phone number (digits, +, -, parentheses allowed).')
        return phone

    def clean_skills(self):
        skills = self.cleaned_data.get('skills', '')
        # normalize skills to comma-separated list
        if skills:
            parts = [s.strip() for s in re.split('[,;\n]+', skills) if s.strip()]
            return ', '.join(parts)
        return skills


ExperienceFormSet = inlineformset_factory(Resume, Experience,
 fields=('company','from_date','to_date','summary'),
 extra=0, can_delete=True,
 widgets={
     'from_date': forms.DateInput(attrs={'type': 'date'}),
     'to_date': forms.DateInput(attrs={'type': 'date'}),
 })

EducationFormSet = inlineformset_factory(Resume, Education,
 fields=('institution','year','grade'),
 extra=0, can_delete=True,
 widgets={
     'year': forms.NumberInput(attrs={'placeholder': 'YYYY'}),
 }) 