from django.db import models
from django.utils.translation import gettext_lazy as _
# from datetime import datetime
# Create your models here.



class Exinokokkozda(models.Model):
    
    F_I_Sh=models.CharField(max_length=100)
    Viloyati=models.CharField(max_length=100)
    Tumani=models.CharField(max_length=100)
    Jinsingiz=models.CharField(max_length=100)
    Kasbingiz=models.CharField(max_length=100)
    Exinokokkoz_haqida_tushuncha_tasavvurga_egamisiz=models.CharField(max_length=100)
    Siz_hayvonlar_bilan_tez_tez_muomalada_bolasizmi_it_boqish_boglangan_erkin_uyda_boladi=models.CharField(max_length=100)
    Xonadoningizda_uy_hayvonlari_bormi=models.CharField(max_length=100)
    Yashash_joyingizdagi_suv_taminoti_qanday=models.CharField(max_length=100)
    Yashash_joyingizda_Axlatni_yoqotish_qaysi_tizimlari_mavjud=models.CharField(max_length=100)
    Shahar_tashqarisida_tomorqa_mavjudmi=models.CharField(max_length=100)
    Uy_xojaligida_hayvon_boqish_qoidalariga_amal_qilasizmi_atrof_muhit_ifloslanishini_oldini_olasizmi=models.CharField(max_length=100)
    Hayvonlarni_parvarishlashdan_keyin_shaxsiy_gigiyenaga_amal_qilasizmi=models.CharField(max_length=100)
    Oilangizda_shaxsiy_gigiyena_qoidalari_haqida_suhbatlashasizmi=models.CharField(max_length=100)
    Kopincha_qaynatilgan_yoki_qaynatilmagan_suv_va_xom_sut_ishlatasizmi=models.CharField(max_length=100)
    Yaxshi_yuvilgan_sabzavot_meva_kokatlar_qulupnoy_va_yer_tutlaridan_foydalanasizmi=models.CharField(max_length=100)
    Kopincha_gosht_mahsulotlarini_qollaysizmi=models.CharField(max_length=100)
    Kokat_va_mevalar_terganingizdan_keyin_ovqatlanishda_oldin_shaxsiy_gigyenaga_amal_qilasizmi=models.CharField(max_length=100)
    Yer_qazish_va_uy_hayvonlarini_parvarish_qilish_paytida_chang_yuqori_bolganligi_sababli_doka_niqoblar_va_respiratorlardan_foydalanasizmi=models.CharField(max_length=100)
    Immunologik_tahlil_haqida_eshtiganmisiz_Masalan_Ig_G_exinokokka=models.CharField(max_length=100)
    Antiparazitar_vositalar_haqida_eshtiganmisiz = models.CharField(max_length=200, blank=True)
    Eshitgan_bolsanngiz_qanday_dozada_qabul_qilgansiz_albendazol_mebendazol_vermoks_zentel=models.CharField(max_length=100)
    Oila_azolaringizdan_kimdir_exinokokk_xastaligi_bilan_ogriganmi=models.CharField(max_length=100)

    def __str__(self):
        return self.F_I_Sh


class Jarrohlik(models.Model):
    
    F_I_Sh=models.CharField(max_length=100)
    Viloyati=models.CharField(max_length=100)
    Tumani=models.CharField(max_length=100)
    Jinsingiz=models.CharField(max_length=100)
    Kasbingiz=models.CharField(max_length=100)
    Operatsiyadan_keyin_ozingizni_qoniqarli_his_qilyapsizmi=models.CharField(max_length=100)
    Operatsiyadan_keyingi_davrda_holsizlik_bosh_ogrigi_titrash_bilan_tana_haroratining_oshishi_noqulaylik_hissi_lohaslik_singari_holatlar_paydo_boldimi=models.CharField(max_length=100)
    Operatsiya_vaqtida_sizga_drenaj_naycha_qoyilganmi=models.CharField(max_length=100)
    Drenaj_naychadan_ajralayotgan_suyuqlik_miqdori_va_xarakterini_nazorat_qilyapsizmi=models.CharField(max_length=100)
    Drenaj_naychasida_ajralayotgan_suyuqlik_davomiyligiga_etibor_berdingizmi=models.CharField(max_length=100)
    Agar_mutaxassis_tavsiya_qilgan_bolsa_drenaj_naychani_vaqti_vaqti_bilan_antiseptik_eritmalar_bilan_yuvishni_unutmadingizmi=models.CharField(max_length=100)
    Drenaj_naychalari_ishlamay_qolgan_holatlar_boldimi=models.CharField(max_length=100)
    Drenaj_aychalari_ishlamay_qolgan_holatda_tibbiy_yordamga_oz_vaqtida_murojaat_qildingizmi=models.CharField(max_length=100)
    Drenaj_naychalari_ishlamay_qolgan_holatda_tana_haroratingiz_kotarildimi=models.CharField(max_length=100)
    Drenaj_naychalari_ishlamay_qolgan_holatda_UTT_rentgenologik_tekshiruv_otkazildimi=models.CharField(max_length=100)
    Operatsiyagacha_bolgan_davrda_antiparazitar_terapiya_qabul_qilganmisiz=models.CharField(max_length=100)
    Operatsiyadan_keyingi_davrda_qancha_vaqt_siz_antiparazitar_preparatlar_qabul_qilgansiz=models.CharField(max_length=100)
    Operatsiyadan_keyingi_davrda_profilaktik_nazorat_tekshiruvi_otkazildimi_UTT_laboratoriya_tahlillar_flyuorografiya_rentgenologik_tekshiruv=models.CharField(max_length=100)
    Oilangizdan_va_qarindoshlaringizdan_birortasi_shu_kasallik_boyicha_operatsiya_qilinganmi=models.CharField(max_length=100)

    def __str__(self):
        return self.F_I_Sh
