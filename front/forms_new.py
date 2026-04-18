from django import forms
from django.core import validators

class StudentForm(forms.Form):
    student_id = forms.CharField(
        min_length=10,
        max_length=10,
        label="学号",
        validators=[
            validators.RegexValidator(r'^202\d{7}$', message="学号必须以202开头，共10位数字")
        ]
    )
    name = forms.CharField(min_length=2, max_length=10, label="姓名")
    age = forms.IntegerField(min_value=15, max_value=30, label="年龄")
    email = forms.EmailField(label="邮箱")
    major = forms.CharField(label="专业")