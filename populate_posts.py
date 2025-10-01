from blog.models import Post,Category
from django.core.management.base import BaseCommand
from typing import Any
import random

class Command(BaseCommand):
    help="THis commands iserts post data"
    
    #delete existing data
    Post.objects.all().delete()
    
    def handle(self, *args:Any, **options:Any):
        titles = [
            "The Beauty of Simplicity",
            "Why Morning Routines Matter",
            "How to Stay Creative in a Busy World",
            "The Art of Letting Go",
            "Small Habits, Big Changes",
            "Silence Is Powerful",
            "The Joy of Doing Nothing",
            "Chasing Curiosity, Not Perfection",
            "Nature as a Teacher",
            "Kindness is Contagious"
        ]

        contents = [
            "In a world full of noise and distractions, simplicity stands out. It helps us focus on what really matters.",
            "Starting your day with intention can set the tone for everything that follows. A morning routine builds momentum.",
            "Creativity isn’t a switch — it’s a practice. Even five minutes a day can keep your imagination sharp.",
            "Holding on to everything weighs you down. Letting go doesn’t mean giving up — it means making room for something new.",
            "The little things you do daily matter more than what you do once in a while. Consistency beats intensity.",
            "We often underestimate the strength in silence. It’s where reflection lives and clarity begins.",
            "In a culture obsessed with productivity, doing nothing is revolutionary. It gives your mind time to breathe.",
            "Perfection stalls progress. Curiosity keeps you moving forward, learning and evolving as you go.",
            "Nature reminds us to be patient, adaptable, and present. Every season has a purpose.",
            "One act of kindness can ripple through many lives. Never underestimate the impact of a simple, kind gesture."
        ]

        img_urls = [
            "https://picsum.photos/id/1015/600/400",
            "https://picsum.photos/id/1005/600/400",
            "https://picsum.photos/id/1021/600/400",
            "https://picsum.photos/id/1025/600/400",
            "https://picsum.photos/id/1035/600/400",
            "https://picsum.photos/id/1040/600/400",
            "https://picsum.photos/id/1052/600/400",
            "https://picsum.photos/id/1062/600/400",
            "https://picsum.photos/id/1074/600/400",
            "https://picsum.photos/id/1084/600/400"
        ]

        categories=Category.objects.all()
        for title,content,img_url in zip(titles,contents,img_urls):
            category=random.choice(categories)
            Post.objects.create(title=title,content=content,img_url=img_url,category=category)

        self.stdout.write(self.style.SUCCESS("Completed inserting Data!"))



