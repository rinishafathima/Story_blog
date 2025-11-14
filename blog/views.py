from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth import authenticate,login as auth_login ,logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
# from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from .models import Post, Comment, ReaderStory
from .forms import UserRegisterForm, CommentForm,ReaderStoryForm
from django.contrib.auth.forms import AuthenticationForm
from .forms import StoryForm
from .models import Story

# Create your views here.
# ------------------------
# HOME PAGE (Blog Listing)
# ------------------------
def home(request):
    posts = Post.objects.all().order_by('-created_at')
    stories=Story.objects.all()
    return render(request, 'home.html', {'posts': posts, 'stories':stories})


# ------------------------
# VIEW A SINGLE POST
# ------------------------
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = Comment.objects.filter(post=post).order_by('-created_at')
    comment_form = CommentForm()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.warning(request, "You need to log in to comment.")
            return redirect('login')
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.user = request.user
            comment.post = post
            comment.save()
            messages.success(request, "Comment added successfully!")
            return redirect('post_detail', pk=post.pk)

    return render(request, 'post_detail.html', {
        'post': post,
        'comments': comments,
        'comment_form': comment_form
    })


# ------------------------
# LIKE A POST
# ------------------------
@login_required
def like_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.user in post.likes.all():
        post.likes.remove(request.user)
        messages.info(request, "You unliked this post.")
    else:
        post.likes.add(request.user)
        messages.success(request, "You liked this post 💚")
    return redirect('post_detail', pk=pk)


# ------------------------
# REGISTER NEW USER
# ------------------------
def register_user(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f"Welcome {username}! Your account has been created 🎉")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserRegisterForm()

    return render(request, 'register.html', {'form': form})


# ------------------------
# LOGIN USER
# ------------------------
def login_user(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    form= AuthenticationForm()

    if request.method == 'POST':
        form= AuthenticationForm(request,data=request.POST)
    if form.is_valid():
        username=form.cleaned_data.get('username')
        password=form.cleaned_data.get('password')
        # username = request.POST['username']
        # password = request.POST['password']
        user=authenticate(username=username,password=password)

        # user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            messages.success(request, f"Welcome back, {user.username}! 🌿")
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        messages.error(request,"invalid username or password")
    return render(request, 'login.html',
{'form':form})

# ------------------------
# LOGOUT USER
# ------------------------
def logout_user(request):
    logout(request)
    messages.info(request, "You’ve logged out successfully 🌙")
    return redirect('home')


# ------------------------
# DELETE COMMENT (Admin or Owner)
# ------------------------
@login_required
def delete_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.user == comment.user or request.user.is_superuser:
        comment.delete()
        messages.info(request, "Comment deleted successfully.")
    else:
        messages.error(request, "You don’t have permission to delete this comment.")
    return redirect('post_detail', pk=comment.post.pk)


# ------------------------
# UPDATE COMMENT (Owner Only)
# ------------------------
@login_required
def update_comment(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    if request.user != comment.user:
        messages.error(request, "You don’t have permission to edit this comment.")
        return redirect('post_detail', pk=comment.post.pk)

    if request.method == 'POST':
        form = CommentForm(request.POST, instance=comment)
        if form.is_valid():
            form.save()
            messages.success(request, "Comment updated successfully.")
            return redirect('post_detail', pk=comment.post.pk)
    else:
        form = CommentForm(instance=comment)

    return render(request, 'update_comment.html', {'form': form})


# ------------------------
# READER STORY SUBMISSION
# ------------------------
@login_required
def share_story(request):
    if request.method == 'POST':
        form = ReaderStoryForm(request.POST, request.FILES)
        if form.is_valid():
            story = form.save(commit=False)
            story.user = request.user
            story.save()
            messages.success(request, "Your story has been shared! 🌸")
            return redirect('reader_stories')
        else:
            messages.error(request, "Something went wrong. Try again!")
    else:
        form = ReaderStoryForm()

    return render(request, 'share_story.html', {'form': form})


# ------------------------
# DISPLAY READER STORIES
# ------------------------
def reader_stories(request):
    stories = ReaderStory.objects.all().order_by('-created_at')
    return render(request, 'reader_stories.html', {'stories': stories})


# ------------------------
# ABOUT ME PAGE
# ------------------------
def about(request):
    return render(request, 'about.html')




@login_required
def share_story(request):
    if request.method == 'POST':
        form = ReaderStoryForm(request.POST, request.FILES)
        if form.is_valid():
            story = form.save(commit=False)
            story.user = request.user
            story.save()
            return redirect('reader_stories')
    else:
        form = ReaderStoryForm()
    return render(request, 'share_story.html', {'form': form})


def reader_stories(request):
    stories = ReaderStory.objects.all().order_by('-created_at')
    return render(request, 'reader_stories.html', {'stories':stories})


@login_required
def update_story(request, pk):
    story = get_object_or_404(Story, pk=pk, author=request.user)  # Use model, not form
    if request.method == 'POST':
        form = StoryForm(request.POST, instance=story)
        if form.is_valid():
            form.save()
            messages.success(request, "Your story was updated successfully 🌿")
            return redirect('home')
    else:
        form = StoryForm(instance=story)
    return render(request, 'update_story.html', {'form': form, 'story': story})


@login_required
def delete_story(request, pk):
    story = get_object_or_404(Story, pk=pk, author=request.user)
    if request.method == 'POST':
        story.delete()
        messages.warning(request, "Your story has been deleted 🫧")
        return redirect('home')
    return render(request, 'confirm_delete.html', {'story': story})




def all_posts(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'posts.html', {'posts': posts})



# def update_story(request, pk):
#     story = get_object_or_404(Story, pk=pk, author=request.user)

#     if request.method == 'POST':
#         form = StoryForm(request.POST, instance=story)
#         if form.is_valid():
#             form.save()
#             messages.success(request, "Your story was updated successfully 🌿")
#             return redirect('home')
#     else:
#         form = StoryForm(instance=story)

#     return render(request, 'update_story.html', {'form': form, 'story': story})