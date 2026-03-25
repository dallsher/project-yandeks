from django.views.generic import TemplateView


class AboutView(TemplateView):
    """Страница "О проекте" на основе CBV"""
    template_name = 'pages/about.html'


class RulesView(TemplateView):
    """Страница "Наши правила" на основе CBV"""
    template_name = 'pages/rules.html'