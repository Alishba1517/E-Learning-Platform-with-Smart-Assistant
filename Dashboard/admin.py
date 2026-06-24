from django.contrib import admin
from Dashboard.models import*
from django.utils import timezone
# Register your models here.




class CourseWeekInline(admin.TabularInline):
    model = CourseWeek
    extra = 1


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'is_top', 'is_active', 'total_weeks', 'total_enrollments', 'paid_enrollments')
    list_editable = ('is_top', 'is_active')
    search_fields = ('title', 'description', 'price', 'category', 'level', 'instructor_name')
    list_filter = ('is_top', 'is_active', 'category', 'level')
    inlines = [CourseWeekInline]
    fieldsets = (
        ('Course', {
            'fields': ('title', 'description', 'price', 'is_top', 'is_active')
        }),
        ('Display Details', {
            'fields': ('icon', 'image', 'category', 'level', 'instructor_name', 'duration', 'total_lessons')
        }),
        ('Detail Page Content', {
            'fields': ('detail_description', 'learning_outcomes', 'requirements', 'certificate_text')
        }),
    )

    def total_weeks(self, obj):
        return obj.weeks.count()
    total_weeks.short_description = 'Weeks'

    def total_enrollments(self, obj):
        return obj.enrollment_set.count()
    total_enrollments.short_description = 'Enrollments'

    def paid_enrollments(self, obj):
        return obj.enrollment_set.filter(payment_status=True).count()
    paid_enrollments.short_description = 'Paid Enrollments'


# @admin.register(ProfileImage)
# class ProfileImageAdmin(admin.ModelAdmin):
#     list_display = ('id', 'photo')


# @admin.register(Student)
# class StudentAdmin(admin.ModelAdmin):
#     list_display = ('name', 'cnic', 'gender', 'phone', 'district', 'education')
#     search_fields = ('name', 'cnic', 'phone', 'district', 'address')
#     list_filter = ('gender', 'province', 'education', 'country')


@admin.register(CourseWeek)
class CourseWeekAdmin(admin.ModelAdmin):
    list_display = ('course', 'week_number', 'lecture_count')
    search_fields = ('course__title',)
    list_filter = ('course',)

    def lecture_count(self, obj):
        return obj.lectures.count()
    lecture_count.short_description = 'Lectures'


@admin.register(CourseLecture)
class CourseLectureAdmin(admin.ModelAdmin):
    list_display = ('title', 'week', 'course_title')
    search_fields = ('title', 'week__course__title')
    list_filter = ('week__course', 'week')

    def course_title(self, obj):
        return obj.week.course.title
    course_title.short_description = 'Course'


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'user_email', 'course', 'payment_status', 'course_fee', 'enrolled_at')
    search_fields = ('user__username', 'user__email', 'course__title')
    list_filter = ('payment_status', 'enrolled_at', 'course')
    autocomplete_fields = ('user', 'course')
    date_hierarchy = 'enrolled_at'

    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = 'Email'

    def course_fee(self, obj):
        return obj.course.price
    course_fee.short_description = 'Fee'


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'profile_image', 'phone', 'qualification', 'country', 'province', 'district')
    search_fields = ('user__username', 'user__email', 'phone', 'qualification', 'district', 'province')
    autocomplete_fields = ('user',)


@admin.register(NewsEvent)
class NewsEventAdmin(admin.ModelAdmin):
    list_display = ('title', 'tag', 'event_date', 'is_active', 'created_at')
    list_editable = ('is_active',)
    search_fields = ('title', 'description', 'button_link')
    list_filter = ('tag', 'is_active', 'event_date')
    date_hierarchy = 'event_date'
    list_per_page = 20


@admin.register(ImportantLink)
class ImportantLinkAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon', 'is_new', 'is_active', 'order', 'created_at')
    list_editable = ('is_new', 'is_active', 'order')
    search_fields = ('title', 'description', 'url')
    list_filter = ('is_new', 'is_active', 'icon')
    list_per_page = 20


@admin.register(VideoProgress)
class VideoProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'lecture', 'watched', 'course_name')
    search_fields = ('user__username', 'user__email', 'lecture__title', 'lecture__week__course__title')
    list_filter = ('watched', 'lecture__week__course')
    autocomplete_fields = ('user', 'lecture')

    def course_name(self, obj):
        return obj.lecture.week.course.title
    course_name.short_description = 'Course'


class OptionInline(admin.TabularInline):
    model = Option
    extra = 4
    min_num = 2
    fields = ('option_text', 'is_correct')


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    fields = ('question_text',)
    show_change_link = True


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'course',
        'time',
        'question_count',
        'total_questions',
        'attempted_students',
        'start_date',
        'expiry_date',
        'status_badge',
    )
    search_fields = ('title', 'course__title', 'icon')
    list_filter = ('course', 'start_date', 'expiry_date')
    date_hierarchy = 'start_date'
    list_per_page = 20
    ordering = ('-id',)
    inlines = [QuestionInline]

    fieldsets = (
        ('Basic Info', {
            'fields': ('course', 'title', 'icon')
        }),
        ('Quiz Rules', {
            'fields': ('time', 'total_questions')
        }),
        ('Availability Window', {
            'fields': ('start_date', 'expiry_date')
        }),
    )

    @admin.display(description='Questions Added')
    def question_count(self, obj):
        return obj.question_set.count()

    @admin.display(description='Attempts')
    def attempted_students(self, obj):
        return obj.quizresult_set.count()

    @admin.display(description='Status')
    def status_badge(self, obj):
        from django.utils import timezone
        now = timezone.now()
        if obj.start_date and now < obj.start_date:
            return 'Upcoming'
        if obj.expiry_date and now >= obj.expiry_date:
            return 'Expired'
        return 'Active'


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('short_question', 'quiz', 'course_name', 'options_count', 'correct_options_count')
    search_fields = ('question_text', 'quiz__title', 'quiz__course__title')
    list_filter = ('quiz', 'quiz__course')
    inlines = [OptionInline]
    autocomplete_fields = ('quiz',)
    list_per_page = 30

    @admin.display(description='Question')
    def short_question(self, obj):
        if len(obj.question_text) > 60:
            return obj.question_text[:60] + '...'
        return obj.question_text

    def course_name(self, obj):
        return obj.quiz.course
    course_name.short_description = 'Course'

    @admin.display(description='Options')
    def options_count(self, obj):
        return obj.option_set.count()

    @admin.display(description='Correct')
    def correct_options_count(self, obj):
        return obj.option_set.filter(is_correct=True).count()


@admin.register(QuizResult)
class QuizResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'score', 'total', 'percentage', 'created_at')
    search_fields = ('user__username', 'user__email', 'quiz__title')
    list_filter = ('quiz', 'created_at')
    date_hierarchy = 'created_at'
    autocomplete_fields = ('user', 'quiz')
    readonly_fields = ('user', 'quiz', 'score', 'total', 'created_at')
    list_per_page = 30

    def has_add_permission(self, request):
        return False

    @admin.display(description='Result %')
    def percentage(self, obj):
        if obj.total == 0:
            return '0%'
        return f"{round((obj.score / obj.total) * 100, 1)}%"


class ExerciseSubmissionInline(admin.TabularInline):
    model = ExerciseSubmission
    extra = 0
    fields = ('user', 'answer_file', 'notes', 'status', 'teacher_feedback', 'submitted_at')
    readonly_fields = ('user', 'answer_file', 'notes', 'submitted_at')
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'topic', 'expiry_date', 'is_active', 'submission_count', 'status_label')
    search_fields = ('title', 'topic', 'description', 'course__title')
    list_filter = ('course', 'is_active', 'start_date', 'expiry_date')
    date_hierarchy = 'created_at'
    autocomplete_fields = ('course', 'created_by')
    inlines = [ExerciseSubmissionInline]
    list_per_page = 20

    fieldsets = (
        ('Exercise Info', {
            'fields': ('course', 'title', 'topic', 'description', 'attachment')
        }),
        ('Availability', {
            'fields': ('start_date', 'expiry_date', 'is_active')
        }),
        ('Owner', {
            'fields': ('created_by',)
        }),
    )

    def save_model(self, request, obj, form, change):
        if not obj.created_by:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)

    @admin.display(description='Submissions')
    def submission_count(self, obj):
        return obj.submissions.count()

    @admin.display(description='Status')
    def status_label(self, obj):
        now = timezone.now()
        if not obj.is_active:
            return 'Inactive'
        if obj.start_date and now < obj.start_date:
            return 'Upcoming'
        if obj.expiry_date and now >= obj.expiry_date:
            return 'Expired'
        return 'Active'


@admin.register(ExerciseSubmission)
class ExerciseSubmissionAdmin(admin.ModelAdmin):
    list_display = ('user', 'exercise', 'course_name', 'status', 'submitted_at', 'reviewed_by', 'reviewed_at')
    search_fields = ('user__username', 'user__email', 'exercise__title', 'exercise__course__title', 'notes')
    list_filter = ('status', 'exercise__course', 'submitted_at')
    date_hierarchy = 'submitted_at'
    autocomplete_fields = ('exercise', 'user', 'reviewed_by')
    readonly_fields = ('submitted_at', 'updated_at', 'reviewed_at')
    list_per_page = 30

    fieldsets = (
        ('Submission', {
            'fields': ('exercise', 'user', 'answer_file', 'notes', 'submitted_at', 'updated_at')
        }),
        ('Teacher Review', {
            'fields': ('status', 'teacher_feedback', 'reviewed_by', 'reviewed_at')
        }),
    )

    def save_model(self, request, obj, form, change):
        if obj.status in [ExerciseSubmission.STATUS_ACCEPTED, ExerciseSubmission.STATUS_REJECTED]:
            if not obj.reviewed_by:
                obj.reviewed_by = request.user
            if not obj.reviewed_at:
                obj.reviewed_at = timezone.now()
        super().save_model(request, obj, form, change)

    @admin.display(description='Course')
    def course_name(self, obj):
        return obj.exercise.course.title


@admin.register(DailyLearning)
class DailyLearningAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'hours')
    search_fields = ('user__username', 'user__email')
    list_filter = ('date',)
    date_hierarchy = 'date'
    autocomplete_fields = ('user',)


class DiscussionReplyInline(admin.TabularInline):
    model = DiscussionReply
    extra = 0
    fields = ('user', 'message', 'created_at')
    readonly_fields = ('created_at',)
    autocomplete_fields = ('user',)


@admin.register(DiscussionThread)
class DiscussionThreadAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'course', 'category', 'reply_count', 'is_pinned', 'is_active', 'created_at')
    list_editable = ('is_pinned', 'is_active')
    search_fields = ('title', 'message', 'user__username', 'course__title')
    list_filter = ('category', 'is_pinned', 'is_active', 'created_at')
    autocomplete_fields = ('user', 'course')
    date_hierarchy = 'created_at'
    inlines = [DiscussionReplyInline]
    list_per_page = 20

    @admin.display(description='Replies')
    def reply_count(self, obj):
        return obj.replies.count()


@admin.register(DiscussionReply)
class DiscussionReplyAdmin(admin.ModelAdmin):
    list_display = ('thread', 'user', 'created_at')
    search_fields = ('thread__title', 'message', 'user__username')
    list_filter = ('created_at',)
    autocomplete_fields = ('thread', 'user')
    date_hierarchy = 'created_at'
    list_per_page = 30
