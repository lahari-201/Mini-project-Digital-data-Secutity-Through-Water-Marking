from django.forms import Form, CharField, PasswordInput, FileField

class RegistrationForm(Form):
    username = CharField(max_length=50)
    name = CharField(max_length=50)
    password = CharField(max_length=50)
    email = CharField(max_length=50)
    mobile = CharField(max_length=50)
    role = CharField(max_length=50)

class UpdateProfileForm(Form):
    name = CharField(max_length=50)
    password = CharField(max_length=50)
    email = CharField(max_length=50)
    mobile = CharField(max_length=50)

class LoginForm(Form):
    username = CharField(max_length=100)
    password = CharField(widget=PasswordInput())

class CommentForm(Form):
    post = CharField(max_length=60)
    comment = CharField(max_length=3000)

class LikeOrDisLikeForm(Form):
    post = CharField(max_length=60)
    likeOrDislike = CharField(max_length=100)
