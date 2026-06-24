from django.contrib import admin

# Register your models here.
from .models import*

# Register your models here.
admin.site.register(Logo)
admin.site.register(HomeHero)
admin.site.register(HeroFeature)
admin.site.register(PowerfulFeature)
admin.site.register(ChooseLearnify)
admin.site.register(HowWork)
admin.site.register(StudentComment)
admin.site.register(JourneySection)
admin.site.register(JourneyProgress)


@admin.register(FooterSetting)
class FooterSettingAdmin(admin.ModelAdmin):
    list_display = ('site_title', 'email', 'phone')


@admin.register(FooterSocialLink)
class FooterSocialLinkAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon_class', 'url', 'is_active', 'order')
    list_editable = ('is_active', 'order')
    search_fields = ('name', 'url')


# ======= Chatbot Integration =========
@admin.register(ChatbotConfig)
class ChatbotConfigAdmin(admin.ModelAdmin):
    list_display = ('bot_name', 'model_type', 'is_active')
    list_editable = ('is_active',)
    
    # Yeh logic ensure karegi ke admin panel par sirf ek hi configuration row bane
    def has_add_permission(self, request):
        if ChatbotConfig.objects.exists():
            return False
        return True
