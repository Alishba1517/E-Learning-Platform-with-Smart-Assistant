from django.db import models
from tinymce.models import HTMLField

# Create your models here.

# ---Navbar Settings---
class Logo(models.Model):

    nav_logo = models.FileField(upload_to='images/',default=None, null=None)
    nav_title = models.CharField(max_length=250)

    def __str__(self):
        return self.nav_title
    
# ----- Hero Section Home Page ---
class HomeHero(models.Model):
    hero_title = models.TextField()
    hero_des = models.TextField()

# ----- Hero Section Features Home Page ---
class HeroFeature(models.Model):
    about_feature = models.CharField(max_length=250)
    offer_feature = models.CharField(max_length=255)

# ----- Home Page Popular Features -----
class PowerfulFeature(models.Model):
    featureIcon = models.CharField(max_length=255, verbose_name = 'Icon Code')
    courseTitle = models.CharField(max_length = 255, verbose_name = 'Course Feature Title')
    courseDes = models.TextField(verbose_name = 'Course Feature Description')

# ---- Home Page Choose Learnify ----
class ChooseLearnify(models.Model):
    choose_icon = models.CharField(max_length=255)
    choose_title = models.CharField(max_length=255)
    choose_desc = models.TextField()

# ---- Home Page How it works ----
class HowWork(models.Model):
    step_num = models.IntegerField()
    step_icon = models.CharField(max_length=255)
    step_title = models.CharField(max_length=100)
    step_desc = models.TextField()

# ---- Home Page Students Comments -----
class StudentComment(models.Model):

    student_name = models.CharField(max_length=100)
    student_education = models.CharField(max_length=55)
    student_img = models.ImageField(upload_to='Student Comments/',default=None, null=None)
    student_comment = models.TextField()

# ---- Jounrney Page -------
class JourneySection(models.Model):
    journey_title = models.CharField(max_length=200)
    journey_desc = models.TextField()

class JourneyProgress(models.Model):
    enrolled_title = models.CharField(max_length=20)
    enrolled_desc = models.CharField(max_length=55)
# -------- Home Page End --------


class FooterSetting(models.Model):
    site_title = models.CharField(max_length=120, default='Learnify LMS')
    description = models.TextField(default='Empowering learners worldwide with quality education and innovative learning solutions.')
    email = models.EmailField(default='info@learnify.com')
    phone = models.CharField(max_length=40, default='+(92) 55123-4567')
    address = models.CharField(max_length=255, default='123 Learning Street, Education City')
    copyright_text = models.CharField(max_length=255, default='2026 Learnify Management System. All rights reserved')
    credit_name = models.CharField(max_length=120, blank=True, default='Alishba Tamemi')

    def __str__(self):
        return self.site_title


class FooterSocialLink(models.Model):
    name = models.CharField(max_length=50)
    icon_class = models.CharField(max_length=100, default='fa-brands fa-facebook-f')
    url = models.URLField()
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self):
        return self.name

# ==== Chatbot Integration =====

# Create your models here. (Is file ke aakhir mein yeh add karein)
class ChatbotConfig(models.Model):
    MODEL_CHOICES = [
        ('gemini-2.5-flash', 'Gemini 2.5 Flash (Fast & Light)'),
        ('gemini-2.5-pro', 'Gemini 2.5 Pro (Detailed Responses)'),
    ]

    bot_name = models.CharField(max_length=100, default="Learnify AI Assistant", verbose_name="Bot Display Name")
    api_key = models.CharField(max_length=255, blank=True, null=True, verbose_name="Google Gemini API Key")
    model_type = models.CharField(max_length=50, choices=MODEL_CHOICES, default='gemini-2.5-flash', verbose_name="AI Model Type")
    is_active = models.BooleanField(default=True, verbose_name="Is Chatbot Active?")
    
    
    system_prompt = models.TextField(
        default="You are Learnify AI, a helpful academic assistant for Learnify LMS. Be friendly, polite, and guide students about their courses and progress clearly.",
        verbose_name="System Instruction / Prompt"
    )
    initial_greeting = models.TextField(
        default="Assalam-o-Alaikum! Welcome to Learnify LMS. How can I assist you with our courses, features, or platform onboarding today?",
        verbose_name="Initial Greeting Message"
    )

    class Meta:
        verbose_name = "Chatbot Configuration"
        verbose_name_plural = "Chatbot Configuration"

    def __str__(self):
        return self.bot_name
