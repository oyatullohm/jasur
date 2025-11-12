from django.shortcuts import render, redirect
from django.views.generic import TemplateView
from .models import *
from django.utils.translation import gettext as _
from django.utils.translation import get_language, activate


from datetime import datetime 
 # Boshida, importlar orasiga






# Create your views here.

def Base(request):
    return render(request,'base.html')

def Index(request):
    return render(request,'index.html')

def Index1(request):
    return render(request,'index1.html')






def Send1(request):
    if request.method == "POST":
        
        F_I_Sh = request.POST['F_I_Sh']
        Viloyati = request.POST['Viloyati']
        Tumani = request.POST['Tumani']
        Jinsingiz = request.POST['Jinsingiz']
        Kasbingiz = request.POST['Kasbingiz']
        Exinokokkoz_haqida_tushuncha_tasavvurga_egamisiz = request.POST['Exinokokkoz_haqida_tushuncha_tasavvurga_egamisiz']
        Siz_hayvonlar_bilan_tez_tez_muomalada_bolasizmi_it_boqish_boglangan_erkin_uyda_boladi = request.POST['Siz_hayvonlar_bilan_tez_tez_muomalada_bolasizmi_it_boqish_boglangan_erkin_uyda_boladi']
        Xonadoningizda_uy_hayvonlari_bormi = request.POST['Xonadoningizda_uy_hayvonlari_bormi']
        Yashash_joyingizdagi_suv_taminoti_qanday = request.POST['Yashash_joyingizdagi_suv_taminoti_qanday']
        Yashash_joyingizda_Axlatni_yoqotish_qaysi_tizimlari_mavjud = request.POST['Yashash_joyingizda_Axlatni_yoqotish_qaysi_tizimlari_mavjud']
        Shahar_tashqarisida_tomorqa_mavjudmi  = request.POST['Shahar_tashqarisida_tomorqa_mavjudmi']
        Uy_xojaligida_hayvon_boqish_qoidalariga_amal_qilasizmi_atrof_muhit_ifloslanishini_oldini_olasizmi = request.POST['Uy_xojaligida_hayvon_boqish_qoidalariga_amal_qilasizmi_atrof_muhit_ifloslanishini_oldini_olasizmi']
        Hayvonlarni_parvarishlashdan_keyin_shaxsiy_gigiyenaga_amal_qilasizmi = request.POST['Hayvonlarni_parvarishlashdan_keyin_shaxsiy_gigiyenaga_amal_qilasizmi']
        Oilangizda_shaxsiy_gigiyena_qoidalari_haqida_suhbatlashasizmi = request.POST['Oilangizda_shaxsiy_gigiyena_qoidalari_haqida_suhbatlashasizmi']
        Kopincha_qaynatilgan_yoki_qaynatilmagan_suv_va_xom_sut_ishlatasizmi = request.POST['Kopincha_qaynatilgan_yoki_qaynatilmagan_suv_va_xom_sut_ishlatasizmi']
        Yaxshi_yuvilgan_sabzavot_meva_kokatlar_qulupnoy_va_yer_tutlaridan_foydalanasizmi = request.POST['Yaxshi_yuvilgan_sabzavot_meva_kokatlar_qulupnoy_va_yer_tutlaridan_foydalanasizmi']
        Kopincha_gosht_mahsulotlarini_qollaysizmi = request.POST['Kopincha_gosht_mahsulotlarini_qollaysizmi']
        Kokat_va_mevalar_terganingizdan_keyin_ovqatlanishda_oldin_shaxsiy_gigyenaga_amal_qilasizmi = request.POST['Kokat_va_mevalar_terganingizdan_keyin_ovqatlanishda_oldin_shaxsiy_gigyenaga_amal_qilasizmi']
        Yer_qazish_va_uy_hayvonlarini_parvarish_qilish_paytida_chang_yuqori_bolganligi_sababli_doka_niqoblar_va_respiratorlardan_foydalanasizmi = request.POST['Yer_qazish_va_uy_hayvonlarini_parvarish_qilish_paytida_chang_yuqori_bolganligi_sababli_doka_niqoblar_va_respiratorlardan_foydalanasizmi']
        Immunologik_tahlil_haqida_eshtiganmisiz_Masalan_Ig_G_exinokokka = request.POST['Immunologik_tahlil_haqida_eshtiganmisiz_Masalan_Ig_G_exinokokka']
        Antiparazitar_vositalar_haqida_eshtiganmisiz = request.POST['Antiparazitar_vositalar_haqida_eshtiganmisiz']
        Eshitgan_bolsanngiz_qanday_dozada_qabul_qilgansiz_albendazol_mebendazol_vermoks_zentel = request.POST['Eshitgan_bolsanngiz_qanday_dozada_qabul_qilgansiz_albendazol_mebendazol_vermoks_zentel']
        Oila_azolaringizdan_kimdir_exinokokk_xastaligi_bilan_ogriganmi = request.POST['Oila_azolaringizdan_kimdir_exinokokk_xastaligi_bilan_ogriganmi']

    Exinokokkozda.objects.create(
                            F_I_Sh=F_I_Sh,
                            Viloyati=Viloyati,
                            Tumani=Tumani,
                            Jinsingiz=Jinsingiz,
                            Kasbingiz=Kasbingiz,
                            Exinokokkoz_haqida_tushuncha_tasavvurga_egamisiz=Exinokokkoz_haqida_tushuncha_tasavvurga_egamisiz,
                            Siz_hayvonlar_bilan_tez_tez_muomalada_bolasizmi_it_boqish_boglangan_erkin_uyda_boladi=Siz_hayvonlar_bilan_tez_tez_muomalada_bolasizmi_it_boqish_boglangan_erkin_uyda_boladi,
                            Xonadoningizda_uy_hayvonlari_bormi=Xonadoningizda_uy_hayvonlari_bormi,
                            Yashash_joyingizdagi_suv_taminoti_qanday=Yashash_joyingizdagi_suv_taminoti_qanday,
                            Yashash_joyingizda_Axlatni_yoqotish_qaysi_tizimlari_mavjud=Yashash_joyingizda_Axlatni_yoqotish_qaysi_tizimlari_mavjud,
                            Shahar_tashqarisida_tomorqa_mavjudmi=Shahar_tashqarisida_tomorqa_mavjudmi,
                            Uy_xojaligida_hayvon_boqish_qoidalariga_amal_qilasizmi_atrof_muhit_ifloslanishini_oldini_olasizmi=Uy_xojaligida_hayvon_boqish_qoidalariga_amal_qilasizmi_atrof_muhit_ifloslanishini_oldini_olasizmi,
                            Hayvonlarni_parvarishlashdan_keyin_shaxsiy_gigiyenaga_amal_qilasizmi=Hayvonlarni_parvarishlashdan_keyin_shaxsiy_gigiyenaga_amal_qilasizmi,
                            Oilangizda_shaxsiy_gigiyena_qoidalari_haqida_suhbatlashasizmi=Oilangizda_shaxsiy_gigiyena_qoidalari_haqida_suhbatlashasizmi,
                            Kopincha_qaynatilgan_yoki_qaynatilmagan_suv_va_xom_sut_ishlatasizmi=Kopincha_qaynatilgan_yoki_qaynatilmagan_suv_va_xom_sut_ishlatasizmi,
                            Yaxshi_yuvilgan_sabzavot_meva_kokatlar_qulupnoy_va_yer_tutlaridan_foydalanasizmi=Yaxshi_yuvilgan_sabzavot_meva_kokatlar_qulupnoy_va_yer_tutlaridan_foydalanasizmi,
                            Kopincha_gosht_mahsulotlarini_qollaysizmi=Kopincha_gosht_mahsulotlarini_qollaysizmi,
                            Kokat_va_mevalar_terganingizdan_keyin_ovqatlanishda_oldin_shaxsiy_gigyenaga_amal_qilasizmi=Kokat_va_mevalar_terganingizdan_keyin_ovqatlanishda_oldin_shaxsiy_gigyenaga_amal_qilasizmi,
                            Yer_qazish_va_uy_hayvonlarini_parvarish_qilish_paytida_chang_yuqori_bolganligi_sababli_doka_niqoblar_va_respiratorlardan_foydalanasizmi=Yer_qazish_va_uy_hayvonlarini_parvarish_qilish_paytida_chang_yuqori_bolganligi_sababli_doka_niqoblar_va_respiratorlardan_foydalanasizmi,
                            Immunologik_tahlil_haqida_eshtiganmisiz_Masalan_Ig_G_exinokokka=Immunologik_tahlil_haqida_eshtiganmisiz_Masalan_Ig_G_exinokokka,
                            Antiparazitar_vositalar_haqida_eshtiganmisiz=Antiparazitar_vositalar_haqida_eshtiganmisiz,
                            Eshitgan_bolsanngiz_qanday_dozada_qabul_qilgansiz_albendazol_mebendazol_vermoks_zentel=Eshitgan_bolsanngiz_qanday_dozada_qabul_qilgansiz_albendazol_mebendazol_vermoks_zentel,
                            Oila_azolaringizdan_kimdir_exinokokk_xastaligi_bilan_ogriganmi=Oila_azolaringizdan_kimdir_exinokokk_xastaligi_bilan_ogriganmi,
                            )
    return redirect('/')





def Send2(request):
    if request.method == "POST":
        
        F_I_Sh = request.POST['F_I_Sh']
        Viloyati = request.POST['Viloyati']
        Tumani = request.POST['Tumani']
        Jinsingiz = request.POST['Jinsingiz']
        Kasbingiz = request.POST['Kasbingiz']
        Operatsiyadan_keyin_ozingizni_qoniqarli_his_qilyapsizmi = request.POST['Operatsiyadan_keyin_ozingizni_qoniqarli_his_qilyapsizmi']
        Operatsiyadan_keyingi_davrda_holsizlik_bosh_ogrigi_titrash_bilan_tana_haroratining_oshishi_noqulaylik_hissi_lohaslik_singari_holatlar_paydo_boldimi = request.POST['Operatsiyadan_keyingi_davrda_holsizlik_bosh_ogrigi_titrash_bilan_tana_haroratining_oshishi_noqulaylik_hissi_lohaslik_singari_holatlar_paydo_boldimi']
        Operatsiya_vaqtida_sizga_drenaj_naycha_qoyilganmi = request.POST['Operatsiya_vaqtida_sizga_drenaj_naycha_qoyilganmi']
        Drenaj_naychadan_ajralayotgan_suyuqlik_miqdori_va_xarakterini_nazorat_qilyapsizmi = request.POST['Drenaj_naychadan_ajralayotgan_suyuqlik_miqdori_va_xarakterini_nazorat_qilyapsizmi']
        Drenaj_naychasida_ajralayotgan_suyuqlik_davomiyligiga_etibor_berdingizmi = request.POST['Drenaj_naychasida_ajralayotgan_suyuqlik_davomiyligiga_etibor_berdingizmi']
        Agar_mutaxassis_tavsiya_qilgan_bolsa_drenaj_naychani_vaqti_vaqti_bilan_antiseptik_eritmalar_bilan_yuvishni_unutmadingizmi = request.POST['Agar_mutaxassis_tavsiya_qilgan_bolsa_drenaj_naychani_vaqti_vaqti_bilan_antiseptik_eritmalar_bilan_yuvishni_unutmadingizmi']
        Drenaj_naychalari_ishlamay_qolgan_holatlar_boldimi = request.POST['Drenaj_naychalari_ishlamay_qolgan_holatlar_boldimi']
        Drenaj_aychalari_ishlamay_qolgan_holatda_tibbiy_yordamga_oz_vaqtida_murojaat_qildingizmi = request.POST['Drenaj_aychalari_ishlamay_qolgan_holatda_tibbiy_yordamga_oz_vaqtida_murojaat_qildingizmi']
        Drenaj_naychalari_ishlamay_qolgan_holatda_tana_haroratingiz_kotarildimi = request.POST['Drenaj_naychalari_ishlamay_qolgan_holatda_tana_haroratingiz_kotarildimi']
        Drenaj_naychalari_ishlamay_qolgan_holatda_UTT_rentgenologik_tekshiruv_otkazildimi = request.POST['Drenaj_naychalari_ishlamay_qolgan_holatda_UTT_rentgenologik_tekshiruv_otkazildimi']
        Operatsiyagacha_bolgan_davrda_antiparazitar_terapiya_qabul_qilganmisiz = request.POST['Operatsiyagacha_bolgan_davrda_antiparazitar_terapiya_qabul_qilganmisiz']
        Operatsiyadan_keyingi_davrda_qancha_vaqt_siz_antiparazitar_preparatlar_qabul_qilgansiz = request.POST['Operatsiyadan_keyingi_davrda_qancha_vaqt_siz_antiparazitar_preparatlar_qabul_qilgansiz']
        Operatsiyadan_keyingi_davrda_profilaktik_nazorat_tekshiruvi_otkazildimi_UTT_laboratoriya_tahlillar_flyuorografiya_rentgenologik_tekshiruv= request.POST['Operatsiyadan_keyingi_davrda_profilaktik_nazorat_tekshiruvi_otkazildimi_UTT_laboratoriya_tahlillar_flyuorografiya_rentgenologik_tekshiruv']
        Oilangizdan_va_qarindoshlaringizdan_birortasi_shu_kasallik_boyicha_operatsiya_qilinganmi = request.POST['Oilangizdan_va_qarindoshlaringizdan_birortasi_shu_kasallik_boyicha_operatsiya_qilinganmi']
        
    Jarrohlik.objects.create(
                            F_I_Sh=F_I_Sh,
                            Viloyati=Viloyati,
                            Tumani=Tumani,
                            Jinsingiz=Jinsingiz,
                            Kasbingiz=Kasbingiz,
                            Operatsiyadan_keyin_ozingizni_qoniqarli_his_qilyapsizmi=Operatsiyadan_keyin_ozingizni_qoniqarli_his_qilyapsizmi,
                            Operatsiyadan_keyingi_davrda_holsizlik_bosh_ogrigi_titrash_bilan_tana_haroratining_oshishi_noqulaylik_hissi_lohaslik_singari_holatlar_paydo_boldimi=Operatsiyadan_keyingi_davrda_holsizlik_bosh_ogrigi_titrash_bilan_tana_haroratining_oshishi_noqulaylik_hissi_lohaslik_singari_holatlar_paydo_boldimi,
                            Operatsiya_vaqtida_sizga_drenaj_naycha_qoyilganmi=Operatsiya_vaqtida_sizga_drenaj_naycha_qoyilganmi,
                            Drenaj_naychadan_ajralayotgan_suyuqlik_miqdori_va_xarakterini_nazorat_qilyapsizmi=Drenaj_naychadan_ajralayotgan_suyuqlik_miqdori_va_xarakterini_nazorat_qilyapsizmi,
                            Drenaj_naychasida_ajralayotgan_suyuqlik_davomiyligiga_etibor_berdingizmi=Drenaj_naychasida_ajralayotgan_suyuqlik_davomiyligiga_etibor_berdingizmi,
                            Agar_mutaxassis_tavsiya_qilgan_bolsa_drenaj_naychani_vaqti_vaqti_bilan_antiseptik_eritmalar_bilan_yuvishni_unutmadingizmi=Agar_mutaxassis_tavsiya_qilgan_bolsa_drenaj_naychani_vaqti_vaqti_bilan_antiseptik_eritmalar_bilan_yuvishni_unutmadingizmi,
                            Drenaj_naychalari_ishlamay_qolgan_holatlar_boldimi=Drenaj_naychalari_ishlamay_qolgan_holatlar_boldimi,
                            Drenaj_aychalari_ishlamay_qolgan_holatda_tibbiy_yordamga_oz_vaqtida_murojaat_qildingizmi=Drenaj_aychalari_ishlamay_qolgan_holatda_tibbiy_yordamga_oz_vaqtida_murojaat_qildingizmi,
                            Drenaj_naychalari_ishlamay_qolgan_holatda_tana_haroratingiz_kotarildimi=Drenaj_naychalari_ishlamay_qolgan_holatda_tana_haroratingiz_kotarildimi,
                            Drenaj_naychalari_ishlamay_qolgan_holatda_UTT_rentgenologik_tekshiruv_otkazildimi=Drenaj_naychalari_ishlamay_qolgan_holatda_UTT_rentgenologik_tekshiruv_otkazildimi,
                            Operatsiyagacha_bolgan_davrda_antiparazitar_terapiya_qabul_qilganmisiz=Operatsiyagacha_bolgan_davrda_antiparazitar_terapiya_qabul_qilganmisiz,
                            Operatsiyadan_keyingi_davrda_qancha_vaqt_siz_antiparazitar_preparatlar_qabul_qilgansiz=Operatsiyadan_keyingi_davrda_qancha_vaqt_siz_antiparazitar_preparatlar_qabul_qilgansiz,
                            Operatsiyadan_keyingi_davrda_profilaktik_nazorat_tekshiruvi_otkazildimi_UTT_laboratoriya_tahlillar_flyuorografiya_rentgenologik_tekshiruv=Operatsiyadan_keyingi_davrda_profilaktik_nazorat_tekshiruvi_otkazildimi_UTT_laboratoriya_tahlillar_flyuorografiya_rentgenologik_tekshiruv,
                            Oilangizdan_va_qarindoshlaringizdan_birortasi_shu_kasallik_boyicha_operatsiya_qilinganmi=Oilangizdan_va_qarindoshlaringizdan_birortasi_shu_kasallik_boyicha_operatsiya_qilinganmi,
                            

                            
                            )
    return redirect('/')
