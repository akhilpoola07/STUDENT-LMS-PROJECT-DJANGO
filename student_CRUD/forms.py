from django import forms
from .models import StudentDetail

class StudentForm(forms.ModelForm):
    class Meta:
        model = StudentDetail
        fields = ["student_name", "email", "course", "enrollment_date"]
        # This makes the enrollment_date field show a calendar picker
        widgets = {
            'enrollment_date': forms.DateInput(attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Automatically add 'form-control' class to all fields
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
'''
from django import forms
from .models import StudentDetail


class StudentForm(forms.ModelForm) :
        class Meta :
                model = StudentDetail
                fields = ["student_name", "email", "course", "enrollment_date"]
                
'''