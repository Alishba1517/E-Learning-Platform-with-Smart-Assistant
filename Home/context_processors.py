from .models import FooterSetting, FooterSocialLink
from .models import ChatbotConfig

def footer_data(request):
    return {
        'footer_setting': FooterSetting.objects.first(),
        'footer_social_links': FooterSocialLink.objects.filter(is_active=True),
    }



def chatbot_settings(request):
    # Database se check karein agar koi configuration active hai
    config = ChatbotConfig.objects.filter(is_active=True).first()
    
    if config:
        return {
            'dynamic_bot_name': config.bot_name,
            'dynamic_bot_greeting': config.initial_greeting,
        }
    
    # Agar database mein koi configuration active na ho toh yeh defaults chalengi
    return {
        'dynamic_bot_name': "Learnify AI Assistant",
        'dynamic_bot_greeting': "Assalam-o-Alaikum! Welcome to Learnify LMS. How can I assist you today?",
    }
