from django.urls import path
from .views import blog_list, blog_detail, post_like, search_result


urlpatterns = [
    path('', blog_list, name="list"),
    path('posts/<int:pk>/',blog_detail, name="detail"),
    path('like_post/<int:pk>/',post_like, name="like"),
    path('posts/search_result/',search_result, name="search")
]


