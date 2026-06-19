from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from .models import *
from .forms import *
# Create your views here.

def homePage(request):
    data=PostModel.objects.all()
    return render(request, 'home.html', {'data':data})


def SignupPage(request):
    form_data=SignupForm()
    if request.method=="POST":
        form_data=SignupForm(request.POST)
        if form_data.is_valid():
            data=form_data.save()
            if data.user_type == "Author":
                AuthorProfileModel.objects.create(
                    user=data
                )
            else:
                ViewerProfileModel.objects.create(
                    user=data
                )
            return redirect('login')
        
    return render(request, 'auth/form.html', {
        'form_data':form_data,
        'title':'Regester Your Account',
        'btn':'Submit'
        })

def loginPage(request):
    form_data=loginForm()
    if request.method=="POST":
        form_data=loginForm(request, request.POST)
        if form_data.is_valid():
            user=form_data.get_user()
            if user:
                login(request, user)
                return redirect('home')
            
    return render(request, 'auth/form.html', {
        'form_data':form_data,
        'title':'Regester Your Account',
        'btn':'Submit'
        })

def logoutPage(request):
    logout(request)
    return redirect('login')

##---profile

def profilePage(request):
    if request.user.user_type == "Author":
        try:
            data=AuthorProfileModel.objects.get(user=request.user)
        except AuthorProfileModel.DoesNotExist:
            data=None
    else:
        try:
            data=ViewerProfileModel.objects.get(user=request.user)
        except ViewerProfileModel.DoesNotExist:
            data=None
    return render(request, 'profile.html', {
        'data':data
    })

def updateProfile(request):
    current_user=request.user
    if request.user.user_type == "Author":
        try:
            data=AuthorProfileModel.objects.get(user=request.user)
        except AuthorProfileModel.DoesNotExist:
            data=None
        form_data=AuthorProfileForm(instance=data)
        if request.method=="POST":
            form_data=AuthorProfileForm(request.POST, request.FILES, instance=data)
            if form_data.is_valid():
                obj=form_data.save(commit=False)
                obj.user=current_user
                obj.save()
                return redirect('profile')
    else:
        try:
            data=ViewerProfileModel.objects.get(user=request.user)
        except ViewerProfileModel.DoesNotExist:
            data=None
        form_data=viewerProfileForm(instance=data)
        if request.method=="POST":
            form_data=viewerProfileForm(request.POST, request.FILES, instance=data)
            if form_data.is_valid():
                obj=form_data.save(commit=False)
                obj.user=current_user
                obj.save()
                return redirect('profile')
    return render(request, 'master/form.html', {
        'form_data':form_data,
        'title':'Update Your Account',
        'btn':'Submit'
        })


def categoryPage(request):
    data=CategoryModel.objects.all()
    return render(request, 'category.html', {'data':data})

def add_categoryPage(request):
    form_data=categoryForm()
    if request.method=="POST":
        form_data=categoryForm(request.POST)
        if form_data.is_valid():
            form_data.save()
            return redirect('category')
    return render(request, 'master/form.html', {
        'form_data':form_data,
        'title':'Add Your Category',
        'btn':'Submit'
        })
    

def edit_categoryPage(request, id):
    try:                 # if user.is_authenticated and user.user_type == "Author"
        data=CategoryModel.objects.get(id=id)
    except CategoryModel.DoesNotExist:
        data=None
    form_data=categoryForm(instance=data)
    if request.method=="POST":
        form_data=categoryForm(request.POST, instance=data)
        if form_data.is_valid():
            form_data.save()
            return redirect('category')
    return render(request, 'master/form.html', {
        'form_data':form_data,
        'title':'Add Your Category',
        'btn':'Submit'
        })
    
def deletCaegoryPage(request, id):
    try:                
        data=CategoryModel.objects.get(id=id)
    except CategoryModel.DoesNotExist:
        data=None
    data.delete()
    return redirect('category')


##---blog

def blogPage(request, id):
    data=PostModel.objects.get(id=id)
    comments=CommentModel.objects.filter(post=data)
    return render(request, 'blog_detail.html', {'data':data, 'comments':comments})

def add_blogPage(request):
    form_data=PostForm()
    if request.method=="POST":
        form_data=PostForm(request.POST, request.FILES)
        if form_data.is_valid():
            obj=form_data.save(commit=False)
            obj.author = request.user
            obj.save()
            return redirect('home')
        
    return render(request, 'master/form.html', {
        'form_data':form_data,
        'title':'Add Your Blog',
        'btn':'Submit'
        })
    
def edit_blogPage(request, id):
    try:                 # if user.is_authenticated and user.user_type == "Author"
        data=PostModel.objects.get(id=id)
    except PostModel.DoesNotExist:
        data=None
    form_data=PostForm(instance=data)
    if request.method=="POST":
        form_data=PostForm(request.POST, request.FILES,instance=data)
        if form_data.is_valid():
            form_data.save()
            return redirect('post', id)
            
    return render(request, 'master/form.html', {
        'form_data':form_data,
        'title':'edit Your Blog',
        'btn':'Submit'
        })
    
def deleteblogPage(request, id):
    try:                 # if user.is_authenticated and user.user_type == "Author"
        data=PostModel.objects.get(id=id)
    except PostModel.DoesNotExist:
        data=None
    data.delete()
    return redirect('home')

##--------comment

def addcommnet(request, id):
    try:
        blogs=PostModel.objects.get(id=id)
    except PostModel.DoesNotExist:
        return redirect('home')
    if request.method=="POST":
        form_data=CommentForm(request.POST)
        if form_data.is_valid():
            obj=form_data.save(commit=False)
            obj.commentor=request.user
            obj.post=blogs
            obj.save()
            return redirect('post', id)
    return redirect('post', id)

def edit_commentPage(request, id):
    try:
        data=CommentModel.objects.get(id=id)
    except CommentModel.DoesNotExist:
        data=None
    form_data=CommentForm(instance=data)
    if request.method=="POST":
        form_data=CommentForm(request.POST, instance=data)
        if form_data.is_valid():
            form_data.save()
            return redirect('post', data.post.id)
    return render(request, 'master/form.html', {
        'form_data':form_data,
        'title':'Edit Your Comment',
        'btn':'Update'
        })

def delete_commentPage(request, id):
    try:
        data=CommentModel.objects.get(id=id)
    except CommentModel.DoesNotExist:
        data=None
    post_id=data.post.id
    data.delete()
    return redirect('post', post_id)

