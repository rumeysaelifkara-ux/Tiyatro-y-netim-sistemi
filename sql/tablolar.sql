
CREATE TABLE [dbo].[Oyunlar] (
    [OyunID] INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    [OyunAdi] NVARCHAR(150) NOT NULL,
    [Yazar] NVARCHAR(100) NOT NULL,
    [Tur] NVARCHAR(50) NOT NULL,
    [SureDakika] INT NOT NULL,
    [Aciklama] NVARCHAR(500) NULL
);
GO

CREATE TABLE [dbo].[Salonlar] (
    [SalonID] INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    [SalonAdi] NVARCHAR(150) NOT NULL,
    [Adres] NVARCHAR(250) NOT NULL,
    [Sehir] NVARCHAR(50) NOT NULL,
    [Kapasite] INT NOT NULL
);
GO

CREATE TABLE [dbo].[Gosterimler] (
    [GosterimID] INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    [OyunID] INT NOT NULL,
    [SalonID] INT NOT NULL,
    [Tarih] DATE NOT NULL,
    [Saat] TIME(7) NOT NULL,
    [BiletFiyati] DECIMAL(10,2) NOT NULL
);
GO

CREATE TABLE [dbo].[Oyuncular] (
    [OyuncuID] INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    [Ad] NVARCHAR(50) NOT NULL,
    [Soyad] NVARCHAR(50) NOT NULL,
    [Telefon] NVARCHAR(20) NULL,
    [Eposta] NVARCHAR(100) NULL
);
GO

CREATE TABLE [dbo].[OyunOyuncular] (
    [OyunID] INT NOT NULL,
    [OyuncuID] INT NOT NULL,
    CONSTRAINT [PK_OyunOyuncular]
    PRIMARY KEY ([OyunID], [OyuncuID])
);
GO

CREATE TABLE [dbo].[Seyirciler] (
    [SeyirciID] INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    [Ad] NVARCHAR(50) NOT NULL,
    [Soyad] NVARCHAR(50) NOT NULL,
    [Telefon] NVARCHAR(20) NOT NULL,
    [Eposta] NVARCHAR(100) NOT NULL
);
GO

CREATE TABLE [dbo].[Biletler] (
    [BiletID] INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    [GosterimID] INT NOT NULL,
    [SeyirciID] INT NOT NULL,
    [KoltukNo] NVARCHAR(10) NOT NULL,
    [BiletTutari] DECIMAL(10,2) NOT NULL,
    [SatinAlmaTarihi] DATETIME2(7) NOT NULL
);
GO

CREATE TABLE [dbo].[Odemeler] (
    [OdemeID] INT IDENTITY(1,1) NOT NULL PRIMARY KEY,
    [BiletID] INT NOT NULL,
    [OdemeTutari] DECIMAL(10,2) NOT NULL,
    [OdemeYontemi] NVARCHAR(30) NOT NULL,
    [OdemeDurumu] NVARCHAR(20) NOT NULL,
    [OdemeTarihi] DATETIME2(7) NOT NULL
);
GO
