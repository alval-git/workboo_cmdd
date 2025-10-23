from django.urls import path
from .api_views import DisasterEventListView, DisasterCategoryListView, DisasterEventDetailView, EquipmentForMapListView

urlpatterns = [
    path('disasters/', DisasterEventListView.as_view(), name="disasters"),
    path('disasters/<int:pk>/', DisasterEventDetailView.as_view(), name='disaster detail'), 
    path('disaster-categories/', DisasterCategoryListView.as_view(), name="disaster-categories"), 
    path('equipment-for-map/', EquipmentForMapListView.as_view(), name="equipment-for-map"), 
]