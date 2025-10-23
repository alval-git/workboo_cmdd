# parser.py
import pandas as pd
import os
import sys
import django
import numpy as np
from django.conf import settings

# Настройка Django
project_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
sys.path.append(project_path)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'workbook_backend.settings')
django.setup()

from app.models import Equipment

# Словарь для преобразования типов оборудования
EQUIPMENT_TYPE_MAPPING = {
    'ДИС': 'DIS',
    'ТВН': 'TVN',
    'ТВ': 'TV',
    'ТПИС': 'TPIS',
    'ПТП': 'PTP',
    # Добавьте другие соответствия при необходимости
}

def safe_int(value):
    """Безопасное преобразование в целое число"""
    try:
        if pd.isna(value):
            return None
        return int(value)
    except (ValueError, TypeError):
        return None

def safe_float(value):
    """Безопасное преобразование в число с плавающей точкой"""
    try:
        if pd.isna(value):
            return None
        return float(value)
    except (ValueError, TypeError):
        return None

def safe_str(value):
    """Безопасное преобразование в строку"""
    try:
        if pd.isna(value):
            return None
        return str(value)
    except (ValueError, TypeError):
        return None

def get_equipment_type(value):
    """Преобразует строковое значение типа оборудования в значение CHOICES"""
    if pd.isna(value):
        return None
    
    value_str = safe_str(value).strip().upper()
    return EQUIPMENT_TYPE_MAPPING.get(value_str, 'OTHER')

def import_equipment():
    file_path = '../data/equipment.xlsx'
    df = pd.read_excel(file_path, sheet_name='База оборудования', header=1)
    
    for index, row in df.iterrows():
        # Пропускаем пустые строки
        if pd.isna(row.get('Объект')) or pd.isna(row.get('Автодор')):
            continue
            
        # Создаем или обновляем запись
        Equipment.objects.update_or_create(
            object_name=safe_str(row.get('Объект')),
            road=safe_str(row.get('А/д')),
            defaults={
                'equipment_type': get_equipment_type(row.get('Тип оборудования')),
                'km': safe_float(row.get('км')),
                'location_details': safe_str(row.get('Уточненное расположение объекта')),
                'latitude': safe_float(row.get('Координаты (широта)')),
                'longitude': safe_float(row.get('Координаты (долгота)')),
                'dis': safe_int(row.get('ДИС')),
                'mini_dis': safe_int(row.get('мини-ДИС')),
                'vk': safe_int(row.get('в/к')),
                'photo': safe_int(row.get('фото')),
                'tablo': safe_int(row.get('табло')),
                'intensity': safe_int(row.get('интенсивность')),
                'bluetooth': safe_int(row.get('Biuetooth')),
                'data_transfer': safe_str(row.get('Передача\nданных')),
                'deu': safe_int(row.get('ДЭУ')),
                'ldd': safe_int(row.get('ЛДД')),
                'road_department': safe_str(row.get('Автодор')),
                'connection_point': safe_str(row.get('Точка \nподключения')),
                'connection_location': safe_str(row.get('Место подключения')),
                'energy_organization': safe_str(row.get('Энергоснабжающая организация')),
                'res': safe_str(row.get('РЭС')),
                'server_phone': safe_str(row.get('сервер связи/тел. ДИС'))
            }
        )

if __name__ == '__main__':
    import_equipment()