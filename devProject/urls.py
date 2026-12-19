
from django.contrib import admin
from django.urls import path, include
from devProject.testApp import views as testapp_views
from api_app import views as api_views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("signup/", testapp_views.SignUpView.as_view(), name="signup"),
    path("", testapp_views.timeline, name="timeline"),
    path("post/<int:pk>/", testapp_views.post_detail, name="post_detail"),
    path("post/<int:pk>/like/", testapp_views.like_post, name="like_post"),
    path("post/<int:pk>/edit/", testapp_views.post_edit, name="post_edit"),
    path("post/<int:pk>/delete/", testapp_views.post_delete, name="post_delete"),
    path("post/new/", testapp_views.post_create, name="post_create"),
    path("api/", api_views.home, name="api_home"),
    path("sns/", include("sns.urls")),
]
