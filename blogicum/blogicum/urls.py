from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from blog import views as blog_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('auth/', include('django.contrib.auth.urls')),
    path('auth/registration/', include('blog.auth_urls')),
    path('', include('blog.urls')),
    path('pages/', include('pages.urls')),
    
    # Запасные URL без namespace (для тестов)
    path('profile/<str:username>/', blog_views.profile, name='profile'),
    path('profile/<str:username>/edit/', blog_views.edit_profile, name='edit_profile'),
]

# Обработчики ошибок
handler404 = 'blogicum.views.page_not_found'
handler500 = 'blogicum.views.server_error'

# Для отладки и медиафайлов
if settings.DEBUG:
    import debug_toolbar
    urlpatterns += (path('__debug__/', include(debug_toolbar.urls)),)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)