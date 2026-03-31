from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('catalog.urls', namespace='catalog')),
    # Встроенные пути Django для логина/логаута
    path('accounts/', include('django.contrib.auth.urls')), 
    # Пути нашего приложения accounts (для регистрации)
    path('accounts/', include('accounts.urls', namespace='accounts')), 

    path('', include('catalog.urls', namespace='catalog')),
    # Внутри urlpatterns = [ ... ] добавь:
    path('orders/', include('orders.urls', namespace='orders')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)