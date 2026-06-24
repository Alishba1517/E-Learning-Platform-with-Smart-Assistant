"""
URL configuration for Learnifylms project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include
from Learnifylms import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home,name='home'), #landing page
    path('popular-courses/<int:course_id>/', views.popular_course_detail, name='popular_course_detail'),
    path('popular-courses/<int:course_id>/enroll/', views.enroll_popular_course, name='enroll_popular_course'),
    path('courses/',views.courses, name='courses'), #Courses page
    path('courses/<int:course_id>/', views.public_course_detail, name='public_course_detail'),
    path('courses/<int:course_id>/enroll/', views.enroll_catalog_course, name='enroll_catalog_course'),
    path('features/',views.features, name='features'), #features page
    path('about/',views.about, name='about'), #About Page
    path('about/instructor/<int:instructor_id>/', views.instructor_profile, name='instructor_profile'),
    path('contact/',views.contact, name='contact'), #Contact Page
    # user authentication system
    path('accounts/', include('accounts.urls')),
    # =====Dashboard====
    path('dashboard/',views.dashboard, name='dashboard'), #dashboard home
    path('profile/', views.profile,name='profile'), # dashboard profile
    path('mycourse/', views.mycourse,name = 'mycourse'), # dashboard courses
    path('progress/', views.progress, name='progress'), # dashboard progress
    path('video/', views.video), # video page
    path('quiz/', views.quiz, name='quiz'), # quiz page
    path('exercise/', views.exercise, name='exercise'), # exercise
    path('exercise/<int:exercise_id>/', views.exercise_detail, name='exercise_detail'),
    path('discussion/', views.discussion, name='discussion'), # discussion page
    path('news-events/', views.news_events, name='news_events'),
    path('important-links/', views.important_links, name='important_links'),
    path('settings/', views.settings, name='settings'),

    #Dashboard Quiz  Details Page
    path('quiz-detail/', views.quiz, name='quiz_detail'),
    path('quiz-app/<int:id>/', views.quiz_app, name='quiz_app'),
    # urls.py mein ye line add karein
    path('save-quiz-result/', views.save_quiz_result, name='save_quiz_result'),
    path('save-progress/', views.save_progress, name='save_progress'),
    path('mycourse/<int:course_id>/videos/', views.video, name='video'),
    path('enroll/<int:course_id>/', views.enroll_course, name='enroll_course'),
    path('fees/<int:enrollment_id>/', views.fees_page, name='fees_page'),
    path('mycourse/<int:course_id>/', views.course_detail, name='course_detail'),

    # ==== Chatbot Integration ====
    path('api/chatbot/', views.chatbot_api, name='chatbot_api'),

]

#it is used for images uploading

urlpatterns+= static(settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)
