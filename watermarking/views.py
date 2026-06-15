from datetime import datetime

from django.shortcuts import render

from watermarking.forms import RegistrationForm, LoginForm, CommentForm, LikeOrDisLikeForm,UpdateProfileForm
from watermarking.models import RegistrationModel, CommentModel, LikeOrDisLikeModel, PostModel
from watermarking.service import getAllPostsBySearch, handle_uploaded_file, create_watermark_both,create_watermark_image,create_watermark_text, getAllPosts

import smtplib
import random

def send_otp(email,otp):

    try:
        s = smtplib.SMTP("smtp.gmail.com", 587)  # 587 is a port number
        s.starttls()
        s.login("sahithireddyyennedla@gmail.com", "cfrasxbzlsbqjtfii")

        s.sendmail("sahithireddyyennedla@gmail.com", email, otp)
        s.quit()

    except Exception as e:
        print("Send OTP via Email","Please enter the valid email address OR check an internet connection")

def registration(request):

    status = False

    if request.method == "POST":
        # Get the posted form
        registrationForm = RegistrationForm(request.POST)

        if registrationForm.is_valid():

            otp = random.randint(1000, 9999)
            otp = str(otp)

            regModel = RegistrationModel()
            regModel.name = registrationForm.cleaned_data["name"]
            regModel.email = registrationForm.cleaned_data["email"]
            regModel.mobile = registrationForm.cleaned_data["mobile"]
            regModel.username = registrationForm.cleaned_data["username"]
            regModel.password = registrationForm.cleaned_data["password"]
            regModel.role = registrationForm.cleaned_data["role"]
            regModel.isverified="no"
            regModel.otp=otp


            send_otp(regModel.email,otp)

            user = RegistrationModel.objects.filter(username=regModel.username).first()

            if user is not None:
                status = False
            else:
                try:
                    regModel.save()
                    status = True
                except:
                    status = False
    if status:
        return render(request, 'index.html', locals())
    else:
        response = render(request, 'registration.html', {"message": "User All Ready Exist"})

    return response

def login(request):

    if request.method == "GET":
        # Get the posted form
        loginForm = LoginForm(request.GET)

        if loginForm.is_valid():

            uname = loginForm.cleaned_data["username"]
            upass = loginForm.cleaned_data["password"]

            if uname == "admin" and upass == "admin":

                request.session['username'] = "admin"
                request.session['role'] = "admin"

                return render(request, 'users.html', {'users':RegistrationModel.objects.all()})

            else:
                user = RegistrationModel.objects.filter(username=uname, password=upass,isverified="yes").first()

                if user is not None:
                    request.session['username'] = uname
                    request.session['role'] = user.role
                    return render(request, "wall.html",{"posts": getAllPosts()})
                else:
                    return render(request, 'index.html', {"message": "Invalid username or Password"})


    return render(request, 'index.html', {"message": "Invalid Credentials"})

def logout(request):
    try:
        del request.session['username']
    except:
        pass
    return render(request, 'index.html', {})

def addPost(request):

    watermarktype = request.POST['watermarktype']
    title = request.POST['title']
    documentfile = request.FILES['documentfile']
    handle_uploaded_file(documentfile)

    merged = ""

    if watermarktype in "text":
        watermarktext = request.POST['watermarkText']
        merged = create_watermark_text(watermarktext, str(documentfile.name))
    elif watermarktype in "image":
        watermarkfile = request.FILES['watermarkfile']
        handle_uploaded_file(watermarkfile)
        merged = create_watermark_image(str(documentfile.name), str(watermarkfile.name))
    elif watermarktype in "both":
        watermarkfile = request.FILES['watermarkfile']
        watermarktext = request.POST['watermarkText']
        handle_uploaded_file(watermarkfile)
        merged = create_watermark_both(watermarktext, str(documentfile.name), str(watermarkfile.name))

    PostModel(username=request.session['username'], title=title, document=merged, datetime=datetime.now()).save()
    return render(request, "wall.html",
                  {"message": "Posted Successfully", "posts": getAllPosts()})

def getposts(request):
    return render(request, "wall.html", {"posts":getAllPosts()})

def search(request):
    return render(request, 'wall.html', {'posts': getAllPostsBySearch(request.GET["query"])})

def postComment(request):

    form = CommentForm(request.POST)

    if form.is_valid():

        comment = form.cleaned_data['comment']
        post_id = request.POST['post']
        dt = datetime.now()

        CommentModel(comment=comment, username=request.session['username'], post=post_id, datetime=dt).save()

        return render(request, "wall.html", {"message": "Your comment is Posted Successfully",
                                             "posts": getAllPosts()})
    else:
        return render(request, "wall.html", {"message": "in valid request", "posts": getAllPosts()})

def likeOrDisLike(request):

    form = LikeOrDisLikeForm(request.GET)

    if form.is_valid():

        ld = form.cleaned_data['likeOrDislike']
        post_id = form.cleaned_data['post']

        islikedOrDisLiked=LikeOrDisLikeModel.objects.filter(username=request.session['username'], post=post_id).count()

        print(islikedOrDisLiked," is Liked?")

        if islikedOrDisLiked==1 :
            LikeOrDisLikeModel.objects.filter(username=request.session['username'],
                                                                  post=post_id).update(status=ld)
        else:
            LikeOrDisLikeModel(status=ld, username=request.session['username'], post=post_id).save()

        return render(request, "wall.html", {"posts": getAllPosts()})

def deletepost(request):

    post_id = request.GET['post']

    PostModel.objects.filter(id=post_id).delete()
    CommentModel.objects.filter(post=post_id).delete()
    LikeOrDisLikeModel.objects.filter(post=post_id).delete()

    return render(request, "wall.html", {"posts": getAllPosts()})

def viewprofile(request):
    user=RegistrationModel.objects.get(username=request.session['username'])
    return render(request, 'viewprofile.html',
                  {"profile": user})

def updateprofile(request):

    if request.method == "POST":
        # Get the posted form
        updateProfileForm = UpdateProfileForm(request.POST)

        if updateProfileForm.is_valid():

            name = updateProfileForm.cleaned_data["name"]
            email = updateProfileForm.cleaned_data["email"]
            mobile = updateProfileForm.cleaned_data["mobile"]
            password = updateProfileForm.cleaned_data["password"]

            RegistrationModel.objects.filter(username=request.session['username']).update(name=name,email=email,mobile=mobile,password=password)

    user = RegistrationModel.objects.get(username=request.session['username'])

    return render(request, 'viewprofile.html', {"profile":user})


def activate_account(request):

    username=request.GET['username']
    otp=request.GET['otp']

    model=RegistrationModel.objects.filter(username=username).first()

    if model is not None:
        if model.otp in otp:
            RegistrationModel.objects.filter(username=username).update(isverified="yes")
            return render(request, 'index.html', {"message": "your account is activated"})
        else:
            return render(request, 'activate.html', {"message":"invalid otp"})
    else:
        return render(request, 'activate.html', {"message":"invalid username"})

def getusers(request):
    return render(request, 'users.html', {'users':RegistrationModel.objects.all()})

def deleteuser(request):
    userid=request.GET['userid']
    RegistrationModel.objects.get(id=userid).delete()
    return render(request, 'users.html', {'users':RegistrationModel.objects.all()})

