
from django.db import models


class Biletler(models.Model):
    biletid = models.AutoField(db_column='BiletID', primary_key=True)
    gosterimid = models.ForeignKey('Gosterimler', models.DO_NOTHING, db_column='GosterimID')
    seyirciid = models.ForeignKey('Seyirciler', models.DO_NOTHING, db_column='SeyirciID')
    koltukno = models.CharField(db_column='KoltukNo', max_length=10, db_collation='Turkish_CI_AS')
    bilettutari = models.DecimalField(db_column='BiletTutari', max_digits=10, decimal_places=2)
    satinalmatarihi = models.DateTimeField(db_column='SatinAlmaTarihi')

    class Meta:
        managed = False
        db_table = 'Biletler'
        unique_together = (('gosterimid', 'koltukno'),)
        verbose_name = "Bilet"
        verbose_name_plural = "Biletler"

    def __str__(self):
        return f"{self.biletid} - {self.koltukno}"


class Gosterimler(models.Model):
    gosterimid = models.AutoField(db_column='GosterimID', primary_key=True)
    oyunid = models.ForeignKey('Oyunlar', models.DO_NOTHING, db_column='OyunID')
    salonid = models.ForeignKey('Salonlar', models.DO_NOTHING, db_column='SalonID')
    tarih = models.DateField(db_column='Tarih')
    saat = models.TimeField(db_column='Saat')
    biletfiyati = models.DecimalField(db_column='BiletFiyati', max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'Gosterimler'
        verbose_name = "Gösterim"
        verbose_name_plural = "Gösterimler"

    def __str__(self):
        return f"{self.oyunid} - {self.tarih}"


class Odemeler(models.Model):
    odemeid = models.AutoField(db_column='OdemeID', primary_key=True)
    biletid = models.OneToOneField(Biletler, models.DO_NOTHING, db_column='BiletID')
    odemetutari = models.DecimalField(db_column='OdemeTutari', max_digits=10, decimal_places=2)
    odemeyontemi = models.CharField(db_column='OdemeYontemi', max_length=30, db_collation='Turkish_CI_AS')
    odemedurumu = models.CharField(db_column='OdemeDurumu', max_length=20, db_collation='Turkish_CI_AS')
    odemetarihi = models.DateTimeField(db_column='OdemeTarihi')

    class Meta:
        managed = False
        db_table = 'Odemeler'
        verbose_name = "Ödeme"
        verbose_name_plural = "Ödemeler"

    def __str__(self):
        return f"Ödeme {self.odemeid} - {self.odemetutari} TL"


class Oyunoyuncular(models.Model):
    pk = models.CompositePrimaryKey('oyunid', 'oyuncuid')
    oyunid = models.ForeignKey('Oyunlar', models.DO_NOTHING, db_column='OyunID')
    oyuncuid = models.ForeignKey('Oyuncular', models.DO_NOTHING, db_column='OyuncuID')

    class Meta:
        managed = False
        db_table = 'OyunOyuncular'
        verbose_name = "Oyun-Oyuncu İlişkisi"
        verbose_name_plural = "Oyun-Oyuncu İlişkileri"

    def __str__(self):
        return f"{self.oyunid} - {self.oyuncuid}"


class Oyuncular(models.Model):
    oyuncuid = models.AutoField(db_column='OyuncuID', primary_key=True)
    ad = models.CharField(db_column='Ad', max_length=50, db_collation='Turkish_CI_AS')
    soyad = models.CharField(db_column='Soyad', max_length=50, db_collation='Turkish_CI_AS')
    telefon = models.CharField(db_column='Telefon', max_length=20, db_collation='Turkish_CI_AS', blank=True, null=True)
    eposta = models.CharField(db_column='Eposta', max_length=100, db_collation='Turkish_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Oyuncular'
        verbose_name = "Oyuncu"
        verbose_name_plural = "Oyuncular"

    def __str__(self):
        return f"{self.ad} {self.soyad}"


class Oyunlar(models.Model):
    oyunid = models.AutoField(db_column='OyunID', primary_key=True)
    oyunadi = models.CharField(db_column='OyunAdi', max_length=150, db_collation='Turkish_CI_AS')
    yazar = models.CharField(db_column='Yazar', max_length=100, db_collation='Turkish_CI_AS')
    tur = models.CharField(db_column='Tur', max_length=50, db_collation='Turkish_CI_AS')
    suredakika = models.IntegerField(db_column='SureDakika')
    aciklama = models.CharField(db_column='Aciklama', max_length=500, db_collation='Turkish_CI_AS', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Oyunlar'
        verbose_name = "Oyun"
        verbose_name_plural = "Oyunlar"

    def __str__(self):
        return self.oyunadi


class Salonlar(models.Model):
    salonid = models.AutoField(db_column='SalonID', primary_key=True)
    salonadi = models.CharField(db_column='SalonAdi', max_length=150, db_collation='Turkish_CI_AS')
    adres = models.CharField(db_column='Adres', max_length=250, db_collation='Turkish_CI_AS')
    sehir = models.CharField(db_column='Sehir', max_length=50, db_collation='Turkish_CI_AS')
    kapasite = models.IntegerField(db_column='Kapasite')

    class Meta:
        managed = False
        db_table = 'Salonlar'
        verbose_name = "Salon"
        verbose_name_plural = "Salonlar"

    def __str__(self):
        return self.salonadi


class Seyirciler(models.Model):
    seyirciid = models.AutoField(db_column='SeyirciID', primary_key=True)
    ad = models.CharField(db_column='Ad', max_length=50, db_collation='Turkish_CI_AS')
    soyad = models.CharField(db_column='Soyad', max_length=50, db_collation='Turkish_CI_AS')
    telefon = models.CharField(db_column='Telefon', max_length=20, db_collation='Turkish_CI_AS')
    eposta = models.CharField(db_column='Eposta', unique=True, max_length=100, db_collation='Turkish_CI_AS')

    class Meta:
        managed = False
        db_table = 'Seyirciler'
        verbose_name = "Seyirci"
        verbose_name_plural = "Seyirciler"

    def __str__(self):
        return f"{self.ad} {self.soyad}"
