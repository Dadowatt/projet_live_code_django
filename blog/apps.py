from django.apps import AppConfig


class BlogConfig(AppConfig):
    name = 'blog'

    def ready(self): # permet de charger l'app au demarrage
        import blog.signals