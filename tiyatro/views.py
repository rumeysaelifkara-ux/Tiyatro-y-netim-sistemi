
from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from django.db import IntegrityError, transaction
from .models import Oyunlar, Gosterimler, Seyirciler, Biletler, Odemeler


def ana_sayfa(request):
    oyunlar = Oyunlar.objects.all()

    gosterimler = Gosterimler.objects.select_related(
        'oyunid', 'salonid'
    ).all()

    return render(request, 'tiyatro/ana_sayfa.html', {
        'oyunlar': oyunlar,
        'gosterimler': gosterimler
    })


def oyun_detay(request, oyun_id):
    oyun = get_object_or_404(Oyunlar, pk=oyun_id)

    gosterimler = Gosterimler.objects.select_related(
        'salonid'
    ).filter(oyunid=oyun)

    return render(request, 'tiyatro/oyun_detay.html', {
        'oyun': oyun,
        'gosterimler': gosterimler
    })


def bilet_al(request):
    gosterimler = Gosterimler.objects.select_related(
        'oyunid', 'salonid'
    ).all()

    hata = None

    if request.method == 'POST':
        try:
            gosterim = get_object_or_404(
                Gosterimler,
                pk=request.POST.get('gosterim')
            )

            ad = request.POST.get('ad', '').strip()
            soyad = request.POST.get('soyad', '').strip()
            telefon = request.POST.get('telefon', '').strip()
            eposta = request.POST.get('eposta', '').strip()
            koltukno = request.POST.get('koltukno', '').strip()

            if not all([ad, soyad, telefon, eposta, koltukno]):
                raise ValueError("Lütfen bütün alanları doldurun.")

            with transaction.atomic():
                seyirci, olusturuldu = Seyirciler.objects.get_or_create(
                    eposta=eposta,
                    defaults={
                        'ad': ad,
                        'soyad': soyad,
                        'telefon': telefon
                    }
                )

                Biletler.objects.create(
                    gosterimid=gosterim,
                    seyirciid=seyirci,
                    koltukno=koltukno,
                    bilettutari=gosterim.biletfiyati,
                    satinalmatarihi=timezone.now()
                )

            return redirect('odeme')

        except IntegrityError:
            hata = "Bu koltuk daha önce satılmış. Başka koltuk seçin."

        except ValueError as e:
            hata = str(e)

        except Exception:
            hata = "İşlem sırasında bir hata oluştu."

    return render(request, 'tiyatro/bilet_al.html', {
        'gosterimler': gosterimler,
        'hata': hata,
        'basari': False
    })


def odeme(request):
    hata = None
    basari = False

    if request.method == 'POST':
        try:
            bilet = get_object_or_404(
                Biletler,
                pk=request.POST.get('bilet')
            )

            yontem = request.POST.get('odemeyontemi')

            if yontem not in ['Nakit', 'Kart', 'Havale']:
                raise ValueError("Geçerli bir ödeme yöntemi seçin.")

            if Odemeler.objects.filter(biletid=bilet).exists():
                raise ValueError("Bu biletin ödemesi zaten yapılmış.")

            Odemeler.objects.create(
                biletid=bilet,
                odemetutari=bilet.bilettutari,
                odemeyontemi=yontem,
                odemedurumu='Başarılı',
                odemetarihi=timezone.now()
            )

            basari = True

        except ValueError as e:
            hata = str(e)

        except IntegrityError:
            hata = "Ödeme veritabanına kaydedilemedi."

        except Exception:
            hata = "Ödeme sırasında bir hata oluştu."

    biletler = Biletler.objects.select_related(
        'gosterimid__oyunid'
    ).filter(odemeler__isnull=True)

    return render(request, 'tiyatro/odeme.html', {
        'biletler': biletler,
        'hata': hata,
        'basari': basari
    })
