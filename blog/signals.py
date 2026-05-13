from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Commentaire


@receiver(post_save, sender=Commentaire)
def notification_commentaire(sender, instance, created, **kwargs):
    if created: # le created est un booleen, ici on vérifie si l'action est une création, on renvoie le titre, l'auteur et le contenu du commentaire
        titre_article = instance.article.titre
        auteur_article = instance.username
        contenu_article = instance.message

    print(f'{'titre_article'} - {auteur_article} - {contenu_article}') 
