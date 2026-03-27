from django.shortcuts import render,get_object_or_404,redirect
from .models import Blog,Comment
from .forms import CommentForm


def blog_list(request):
    posts    = Blog.objects.all()
    carousel = Blog.objects.all().order_by('-id')[:4]
    return render(request, 'list.html', {"posts":posts, "carousel":carousel})


def blog_detail(request, pk):
    posts   = get_object_or_404(Blog, pk=pk)
    comments= posts.comments.all()
    
    if request.method == "POST":
        form = CommentForm(request.POST)
        
        if form.is_valid:
            comment = form.save(commit=False)
            comment.posts = posts
            comment.save()
            
            return redirect('detail', pk=pk)
    else:
        form = CommentForm()
        
    return render(request, 'detail.html', {"posts":posts, "comments":comments, "form":form})


def post_like(request, pk):
    post = get_object_or_404(Blog, pk=pk)
    post.likes += 1
    post.save()
    return redirect('detail', pk=pk)


def search_result(request):
    query   = request.GET.get('q','')
    results  = Blog.objects.filter(title__icontains=query)
    return render(request, 'search.html', {'query': query, 'results':results})