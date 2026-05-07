from django import forms



from demoapp.models import Student, College


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

class collegeForm(forms.ModelForm):
    class Meta:
        model = College
        fields = '__all__'