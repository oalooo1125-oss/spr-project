from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField


class CriminalCode(models.Model):
    title = models.CharField('Название', max_length=200, default='Уголовный кодекс')
    content = RichTextUploadingField('Содержание', blank=True)
    document = models.FileField('PDF-файл кодекса', upload_to='documents/criminal/', blank=True, null=True)
    updated_at = models.DateTimeField('Обновлено', auto_now=True)

    class Meta:
        verbose_name = 'Уголовный кодекс'
        verbose_name_plural = 'Уголовный кодекс'

    def __str__(self):
        return self.title


class Constitution(models.Model):
    title = models.CharField('Название', max_length=200, default='Конституция')
    content = RichTextUploadingField('Содержание', blank=True)
    document = models.FileField('PDF-файл конституции', upload_to='documents/constitution/', blank=True, null=True)
    updated_at = models.DateTimeField('Обновлено', auto_now=True)

    class Meta:
        verbose_name = 'Конституция'
        verbose_name_plural = 'Конституция'

    def __str__(self):
        return self.title


class News(models.Model):
    title = models.CharField('Заголовок', max_length=200)
    image = models.ImageField('Изображение', upload_to='news/', blank=True, null=True)
    content = RichTextUploadingField('Содержание')
    pub_date = models.DateTimeField('Дата публикации', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлено', auto_now=True)

    class Meta:
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'
        ordering = ['-pub_date']

    def __str__(self):
        return self.title


class StateSymbol(models.Model):
    name = models.CharField('Название', max_length=200)
    image = models.ImageField('Изображение (JPG/PNG)', upload_to='symbols/images/')
    audio = models.FileField('Аудио (MP3)', upload_to='symbols/audio/', blank=True, null=True)
    description = RichTextUploadingField('Описание', blank=True)
    order = models.PositiveSmallIntegerField('Порядок', default=0)

    class Meta:
        verbose_name = 'Гос. символ'
        verbose_name_plural = 'Гос. символы'
        ordering = ['order']

    def __str__(self):
        return self.name