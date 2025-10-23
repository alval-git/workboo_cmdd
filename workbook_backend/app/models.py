from django.db import models

# Create your models here.
class DisasterCategory(models.Model):
    slug = models.SlugField(unique=True, verbose_name="URL категории неисправности")
    disaster_category_name = models.CharField(max_length=50, verbose_name="Название категории неисправности")

    def __str__(self):
        return "{}".format(self.disaster_category_name)


class Equipment(models.Model):
    EQUIPMENT_TYPE_CHOICES = [
        ('DIS', 'ДИС'),
        ('TVN', 'ТВН'),
        ('TV', 'ТВ'),
        ('TPIS', 'ТПИС'),
        ('PTP', 'ПТП'),
        ('OTHER', 'Другое'),
    ]
    equipment_type = models.CharField(
        max_length=10, 
        choices=EQUIPMENT_TYPE_CHOICES, 
        verbose_name="Тип оборудования",
        blank=True, 
        null=True
    )    
    object_name = models.CharField(max_length=255, verbose_name="Объект", blank=True, null=True)
    road = models.CharField(max_length=50, verbose_name="А/д", blank=True, null=True)
    km = models.FloatField(blank=True, null=True, verbose_name="км")
    location_details = models.CharField(max_length=255, blank=True, null=True, verbose_name="Уточненное расположение")
    latitude = models.FloatField(blank=True, null=True, verbose_name="Широта")
    longitude = models.FloatField(blank=True, null=True, verbose_name="Долгота")
    dis = models.IntegerField(default=0, blank=True, null=True, verbose_name="ДИС")
    mini_dis = models.IntegerField(default=0, blank=True, null=True, verbose_name="мини-ДИС")
    vk = models.IntegerField(default=0, blank=True, null=True, verbose_name="в/к")
    photo = models.IntegerField(default=0, blank=True, null=True, verbose_name="фото")
    tablo = models.IntegerField(default=0, blank=True, null=True, verbose_name="табло")
    intensity = models.IntegerField(default=0, blank=True, null=True, verbose_name="интенсивность")
    bluetooth = models.IntegerField(default=0, blank=True, null=True, verbose_name="Bluetooth")
    data_transfer = models.CharField(max_length=50, blank=True, null=True, verbose_name="Передача данных")
    deu = models.IntegerField(blank=True, null=True, verbose_name="ДЭУ")
    ldd = models.IntegerField(blank=True, null=True, verbose_name="ЛДД")
    road_department = models.CharField(max_length=100, blank=True, null=True, verbose_name="Автодор")
    connection_point = models.CharField(max_length=255, blank=True, null=True, verbose_name="Точка подключения")
    connection_location = models.TextField(blank=True, null=True, verbose_name="Место подключения")
    energy_organization = models.CharField(max_length=255, blank=True, null=True, verbose_name="Энергоснабжающая организация")
    res = models.CharField(max_length=255, blank=True, null=True, verbose_name="РЭС")
    server_phone = models.CharField(max_length=50, blank=True, null=True, verbose_name="сервер связи/тел. ДИС")

    class Meta:
        verbose_name = "Оборудование"
        verbose_name_plural = "Оборудование"

    def __str__(self):
        return f"{self.equipment_type} {self.object_name}"
    

class DisasterEvent(models.Model):
    disaster_object = models.ForeignKey(Equipment, on_delete=models.CASCADE, blank=True)
    location = models.CharField(max_length=100, verbose_name="Расположение", null=True, blank=True)
    informed = models.CharField(max_length=100, verbose_name="Проинформирован", null=True, blank=True)
    registration_datetime = models.DateTimeField(blank=True)
    fixed_datetime = models.DateTimeField(null=True, blank=True)
    REGION_CHOICES = [("Brest", "Брестская"), ("Vitebsk", "Витебская"), 
                      ("Gomel", "Гомельская"), ("Grodno", "Гродненская"),
                      ("Minsk", "Минская"), ("Mogilev", "Могилевская")]
    region = models.CharField(max_length=12, choices=REGION_CHOICES, verbose_name="Область", default='Minsk', blank=True)
    disaster_category = models.ForeignKey(DisasterCategory, on_delete=models.CASCADE, blank=True)
    note = models.CharField(max_length=500, verbose_name="Примечание",  blank=True, null=True)
    disaster_reason = models.CharField(max_length=100, verbose_name="Причина неисправности",  blank=True, null=True)
    def __str__(self):
        return "{}".format(self.disaster_object)