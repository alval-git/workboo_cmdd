import django_filters
from django.db import models
from ..models import DisasterEvent, Equipment
from django.utils import timezone
from datetime import timedelta


class DisasterFilter(django_filters.FilterSet):
    # Фильтр по категории (точное совпадение или выбор из списка)
    disaster_category = django_filters.CharFilter(
        field_name='disaster_category__id',  # Для связи по slug
        lookup_expr='iexact',
        label='Категория'
    )
    
    region = django_filters.CharFilter(
        field_name='region',
        lookup_expr='iexact',
        label='Область'
    )
    
    # Текстовый поиск (по нескольким полям)
    search = django_filters.CharFilter(
        method='custom_search',
        label='Поиск по тексту'
    )
    
    
    

   # Фильтр по периоду "с-по"
    start_date = django_filters.DateFilter(
        field_name='registration_datetime', 
        lookup_expr='gte',
        label='Дата начала (YYYY-MM-DD)'
    )
    end_date = django_filters.DateFilter(
        field_name='registration_datetime', 
        lookup_expr='lte',
        label='Дата окончания (YYYY-MM-DD)'
    )

    class Meta:
        model = DisasterEvent
        fields = ['disaster_category', 'note', 'location', 'registration_datetime', 'region']  # Стандартные поля

    def custom_search(self, queryset, name, value):
        """Поиск по нескольким полям с помощью Q-объектов"""
        return queryset.filter(
            models.Q(note__icontains=value) |
            models.Q(informed__icontains=value) |
            models.Q(location__icontains=value) |
            models.Q(disaster_object__icontains=value) |
            models.Q(disaster_reason__icontains=value)
        ).distinct()

    def filter_by_period(self, queryset, name, value):
        """Фильтрация по предопределенным периодам"""
        now = timezone.now()
        if value == 'today':
            return queryset.filter(created_at__date=now.date())
        elif value == 'week':
            start = now - timezone.timedelta(days=now.weekday())
            return queryset.filter(created_at__gte=start)
        elif value == 'month':
            return queryset.filter(
                created_at__year=now.year,
                created_at__month=now.month
            )
        elif value == 'year':
            return queryset.filter(created_at__year=now.year)
        return queryset
    

class EquipmentFilter(django_filters.FilterSet):
    class Meta:
        model = Equipment
        fields = ['object_name', 'equipment_type', 'road', 'km']  # Стандартные поля

   

    