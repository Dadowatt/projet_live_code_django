from django.urls import path 
from .views import ArticleListView, CategorieListView, ArticleDetailView, ConnexionLoginView, InscriptionView, CommentUpdateView, CommentDeleteView


urlpatterns = [
    path('articles', ArticleListView.as_view(), name='liste_article'),
    path('categories', CategorieListView.as_view(), name='liste_categorie'),
    path('detail_article/<int:pk>', ArticleDetailView.as_view(), name='detail_article'),
    path('article/<int:pk>/edit', CommentUpdateView.as_view(), name='update_comment'),
    path('article/<int:pk>/delete', CommentDeleteView.as_view(), name='delete_comment'),
    path('register/', InscriptionView.as_view(), name='register'),

]
