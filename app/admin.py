from django.contrib import admin
from .models import *
from import_export.formats.base_formats import XLS, XLSX

from import_export.admin import ImportExportModelAdmin

admin.site.site_header ='Super Blog amin'
admin.site.site_title ='Super Blog amin'
admin.site.index_title ='Super Blog amin'


class export(ImportExportModelAdmin, admin.ModelAdmin):
    formats = [XLS, XLSX]




# Register your models here.
admin.site.register(Exinokokkozda,export),
admin.site.register(Jarrohlik,export),