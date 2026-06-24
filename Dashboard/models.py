from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from tinymce.models import HTMLField

# Create your models here.
# ---- Unified course catalogue ----
class Course(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    price = models.CharField(max_length=55, default='Free')
    is_top = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)

    icon = models.CharField(max_length=100, verbose_name='Course Icon', default='fas fa-code fa-3x')
    image = models.ImageField(upload_to='App1/courses/', null=True, blank=True)
    category = models.CharField(max_length=100, blank=True, default='General')
    level = models.CharField(max_length=100, blank=True, default='Beginner Friendly')
    instructor_name = models.CharField(max_length=255, blank=True, default='Learnify Instructor')
    duration = models.CharField(max_length=100, blank=True, default='8 Weeks')
    total_lessons = models.CharField(max_length=100, blank=True, default='24 Lessons')
    detail_description = HTMLField(blank=True, default='')
    learning_outcomes = models.TextField(
        blank=True,
        default='Core concepts explained step by step.\nPractical lessons and examples.\nQuiz and progress support.\nDashboard access after enrollment.'
    )
    requirements = models.TextField(
        blank=True,
        default='Basic computer knowledge.\nA laptop or mobile device.\nInterest in learning consistently.'
    )
    certificate_text = models.CharField(max_length=255, blank=True, default='Certificate available after course completion.')

    class Meta:
        ordering = ['title']

    def __str__(self):
        return self.title

    @property
    def c_icon(self):
        return self.icon

    @property
    def c_title(self):
        return self.title

    @property
    def c_fees(self):
        return self.price

    @property
    def courseName(self):
        return self.category or self.title

    @property
    def courseDes(self):
        return self.description or self.title

    @property
    def coursePrice(self):
        return self.price

    @property
    def topCourseImg(self):
        return self.image

    @property
    def course_name(self):
        return self.title

    @property
    def course_level(self):
        return self.level

    @property
    def course_tag(self):
        return self.category

    @property
    def course_price(self):
        return self.price

    @property
    def course_img(self):
        return self.image

    @property
    def instructName(self):
        return self.instructor_name

    @property
    def course_duration(self):
        return self.duration

# Week Model Course-Wise 
class CourseWeek(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete= models.CASCADE,
        related_name = "weeks"
    )
    week_number = models.PositiveBigIntegerField()

    def __str__(self):
        return f"{self.course.title} - Week {self.week_number}"
    
# Lecture Model Week Wise 
class CourseLecture(models.Model):
    week = models.ForeignKey(
        CourseWeek,
        on_delete = models.CASCADE,
        related_name = "lectures"
    )
    title = models.CharField(max_length=200)
    video_url = models.URLField()

    def __str__(self):
        return self.title
    
# ========= Fees Payment integration ====
class Enrollment(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    course = models.ForeignKey(Course, on_delete = models.CASCADE)
    payment_status = models.BooleanField(default = False)
    enrolled_at = models.DateTimeField(auto_now_add = True)

    class Meta:
        unique_together = ('user', 'course')
    
    def __str__(self):
        return f"{self.user.username} - {self.course.title}"

    @property
    def is_paid(self):
        return self.payment_status

    @is_paid.setter
    def is_paid(self, value):
        self.payment_status = value


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    profile_image = models.ImageField(upload_to='profile_images/', null=True, blank=True,default='default/user.png')
    phone = models.CharField(max_length=20, blank=True)
    qualification = models.CharField(max_length=120, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    cnic = models.CharField(max_length=30, blank=True)
    country = models.CharField(max_length=80, default='Pakistan', blank=True)
    province = models.CharField(max_length=80, blank=True)
    district = models.CharField(max_length=80, blank=True)
    address = models.TextField(blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.username} Profile"
    
# ====== News and Events Page ======
class NewsEvent(models.Model):
    TAG_CHOICES = (
        ('news', 'News'),
        ('event', 'Event'),
        ('announcement', 'Announcement'),
        ('course', 'Course Update'),
    )

    BUTTON_CHOICES = (
        ('read', 'Read More'),
        ('register', 'Register Now'),
        ('schedule', 'View Schedule'),
        ('course', 'Go to Course'),
    )

    title = models.CharField(max_length=255)
    description = models.TextField()
    tag = models.CharField(max_length=30, choices=TAG_CHOICES, default='news')
    event_date = models.DateField(default=timezone.localdate)
    button_text = models.CharField(max_length=30, choices=BUTTON_CHOICES, default='read')
    button_link = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-event_date', '-created_at']
        verbose_name = 'News & Event'
        verbose_name_plural = 'News & Events'

    def __str__(self):
        return self.title


# ======== Important Links =======
class ImportantLink(models.Model):
    ICON_CHOICES = (
        ('fa-solid fa-file-pdf', 'PDF'),
        ('fa-solid fa-file-word', 'Word'),
        ('fa-solid fa-video', 'Video'),
        ('fa-solid fa-link', 'Link'),
        ('fa-solid fa-book', 'Course Material'),
        ('fa-solid fa-circle-info', 'Information'),
    )

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=60, choices=ICON_CHOICES, default='fa-solid fa-link')
    url = models.URLField()
    is_new = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = 'Important Link'
        verbose_name_plural = 'Important Links'

    def __str__(self):
        return self.title
    
# Dynamic Video Page
# ===== Video Progress Tracking =====
class VideoProgress(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    lecture = models.ForeignKey(CourseLecture, on_delete=models.CASCADE)
    watched = models.BooleanField(default=False)

    class Meta:
        unique_together = ('user', 'lecture')

    def __str__(self):
        return f"{self.user.username} - {self.lecture.title} - {self.watched}"

# ====== Dynamic Quiz Page ========

# Quiz Model
# Is model ko replace karein (models.py mein)
class Quiz(models.Model):
    # NEW FIELD: Ab har quiz ek specific course se link hoga
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="quizzes", null=True, blank=True)
    title = models.CharField(max_length=200)
    icon = models.CharField(max_length=100)  # fontawesome class
    total_questions = models.IntegerField()
    time = models.IntegerField()  # minutes
    start_date = models.DateTimeField(null=True, blank=True)
    expiry_date = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.title} ({self.course.title if self.course else 'No Course'})"


# Question Model
class Question(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    question_text = models.TextField()

    def __str__(self):
        return self.question_text


# Options Model
class Option(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    option_text = models.CharField(max_length=200)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return self.option_text
    
class QuizResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE)
    score = models.IntegerField()
    total = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'quiz')

    def __str__(self):
        return f"{self.user.username} - {self.quiz.title}"


# ====== Dynamic Exercises / Assignments ======
class Exercise(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="exercises")
    title = models.CharField(max_length=200)
    topic = models.CharField(max_length=200, blank=True)
    description = models.TextField()
    attachment = models.FileField(upload_to='exercises/', null=True, blank=True)
    start_date = models.DateTimeField(null=True, blank=True)
    expiry_date = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="created_exercises")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.course.title}"

    @property
    def is_expired(self):
        return bool(self.expiry_date and timezone.now() >= self.expiry_date)

    @property
    def not_started(self):
        return bool(self.start_date and timezone.now() < self.start_date)

    @property
    def is_available(self):
        return self.is_active and not self.is_expired and not self.not_started


class ExerciseSubmission(models.Model):
    STATUS_PENDING = 'pending'
    STATUS_ACCEPTED = 'accepted'
    STATUS_REJECTED = 'rejected'

    STATUS_CHOICES = (
        (STATUS_PENDING, 'Pending'),
        (STATUS_ACCEPTED, 'Accepted'),
        (STATUS_REJECTED, 'Rejected'),
    )

    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE, related_name="submissions")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="exercise_submissions")
    answer_file = models.FileField(upload_to='exercise_submissions/')
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_PENDING)
    teacher_feedback = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    reviewed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="reviewed_exercises")
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ('exercise', 'user')
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.user.username} - {self.exercise.title} - {self.get_status_display()}"

# Weekly Progress Chart 
# --- Naya Model Chart ke liye (Daily Learning Hours) ---
class DailyLearning(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    hours = models.FloatField(default=0.0)

    class Meta:
        unique_together = ('user', 'date')

    def __str__(self):
        return f"{self.user.username} - {self.date} - {self.hours}h"


# ====== Community Discussion ======
class DiscussionThread(models.Model):
    CATEGORY_CHOICES = (
        ('general', 'General'),
        ('course', 'Course Help'),
        ('quiz', 'Quiz Help'),
        ('exercise', 'Exercise Help'),
        ('technical', 'Technical Support'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='discussion_threads')
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True, related_name='discussion_threads')
    title = models.CharField(max_length=180)
    message = models.TextField()
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='general')
    attachment = models.FileField(upload_to='discussion/', null=True, blank=True)
    is_pinned = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_pinned', '-created_at']

    def __str__(self):
        return self.title


class DiscussionReply(models.Model):
    thread = models.ForeignKey(DiscussionThread, on_delete=models.CASCADE, related_name='replies')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='discussion_replies')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
        verbose_name = 'Discussion Reply'
        verbose_name_plural = 'Discussion Replies'

    def __str__(self):
        return f"{self.user.username} reply on {self.thread.title}"

