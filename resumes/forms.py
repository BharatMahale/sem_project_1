from django import forms
from django.forms import inlineformset_factory
from .models import Resume, Experience, Education, Skill
class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['name','title','location','phone','email','objective']
        widgets = {'objective': forms.Textarea(attrs={'rows':3}), 'title': forms.TextInput()}
ExperienceFormSet = inlineformset_factory(Resume, Experience, fields=['company','role','start_year','end_year','bullet1','bullet2','bullet3','bullet4'], extra=2, can_delete=True)
EducationFormSet = inlineformset_factory(Resume, Education, fields=['institution','degree','major','minor','year'], extra=2, can_delete=True)
SkillFormSet = inlineformset_factory(Resume, Skill, fields=['name'], extra=6, can_delete=True)
