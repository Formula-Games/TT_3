import pygame
import sys
from enum import Enum
import random

# Pygame'ni boshlash
pygame.init()

# O'yin sozlamalari
OYNA_KENGLIGI = 600
OYNA_BALANDLIGI = 700
KATAK_OLCHAMI = 200
KATAK_CHETI = 5
TUGMA_BALANDLIGI = 50

# Ranglar
OQRANG = (255, 255, 255)
QORRANG = (0, 0, 0)
SHERRANG = (200, 200, 200)
OQ_TOSH = (255, 255, 255)
QOR_TOSH = (50, 50, 50)
PUSHTI = (255, 200, 200)
SARIQ = (255, 255, 0)

class OyinHolati(Enum):
    """O'yin holatlari"""
    DAVOMIY = 1
    OQ_YUTDI = 2
    QOR_YUTDI = 3
    DURANG = 4

class TT3Oyini:
    """TT_3 O'yini - Shashka 3x3"""
    
    def __init__(self):
        # Pygame sozlamalari
        self.oyna = pygame.display.set_mode((OYNA_KENGLIGI, OYNA_BALANDLIGI))
        pygame.display.set_caption("TT_3 - Shashka O'yini")
        self.soat = pygame.time.Clock()
        self.shrift_katta = pygame.font.Font(None, 40)
        self.shrift_kichik = pygame.font.Font(None, 30)
        
        # O'yin holati
        self.taxta = [0] * 9  # 0=bo'sh, 1=oq, 2=qora
        self.hozirgi_oyinchi = 1  # 1=oq (insan), 2=qora (AI)
        self.holati = OyinHolati.DAVOMIY
    
    def taxta_reset_qil(self):
        """Taxtani tozalash va o'yinni qayta boshlash"""
        self.taxta = [0] * 9
        self.hozirgi_oyinchi = 1
        self.holati = OyinHolati.DAVOMIY
    
    def indeksni_topish(self, x, y):
        """Sichqoncha pozitsiyasidan katak indeksini topish"""
        if y > OYNA_BALANDLIGI - TUGMA_BALANDLIGI:
            return None
        
        satr = y // KATAK_OLCHAMI
        ustun = x // KATAK_OLCHAMI
        
        if satr < 3 and ustun < 3:
            return satr * 3 + ustun
        return None
    
    def tosh_qoy(self, indeks):
        """Tosh qo'yish va o'yin logikasi"""
        if indeks is None or self.taxta[indeks] != 0:
            return False
        
        # Tosh qo'yish
        self.taxta[indeks] = self.hozirgi_oyinchi
        
        # G'olib tekshirish
        if self.golib_tekshir(self.hozirgi_oyinchi):
            if self.hozirgi_oyinchi == 1:
                self.holati = OyinHolati.OQ_YUTDI
            else:
                self.holati = OyinHolati.QOR_YUTDI
            return True
        
        # Durang tekshirish
        if 0 not in self.taxta:
            self.holati = OyinHolati.DURANG
            return True
        
        # O'yinchini almashtirish
        self.hozirgi_oyinchi = 3 - self.hozirgi_oyinchi
        
        # AI o'ynashi (qora toshlar)
        if self.hozirgi_oyinchi == 2:
            pygame.time.wait(500)  # Kuting AI o'ynashsin
            self.ai_oyn()
        
        return True
    
    def ai_oyn(self):
        """Sun'iy intellekt o'ynashi"""
        # Bo'sh pozitsiyalarni topish
        bosh_pozitsiyalar = [i for i, x in enumerate(self.taxta) if x == 0]
        
        if not bosh_pozitsiyalar:
            return
        
        # 1-qadam: O'z g'olibini topish
        for i in bosh_pozitsiyalar:
            self.taxta[i] = 2
            if self.golib_tekshir(2):
                self.hozirgi_oyinchi = 1
                return
            self.taxta[i] = 0
        
        # 2-qadam: Raqibni to'sish (oq tosh)
        for i in bosh_pozitsiyalar:
            self.taxta[i] = 1
            if self.golib_tekshir(1):
                self.taxta[i] = 2
                self.hozirgi_oyinchi = 1
                return
            self.taxta[i] = 0
        
        # 3-qadam: Markazt oq
        if self.taxta[4] == 0:
            self.taxta[4] = 2
            self.hozirgi_oyinchi = 1
            return
        
        # 4-qadam: Burchaklar
        burchaklar = [0, 2, 6, 8]
        burchaklar_bosh = [i for i in burchaklar if self.taxta[i] == 0]
        if burchaklar_bosh:
            self.taxta[random.choice(burchaklar_bosh)] = 2
            self.hozirgi_oyinchi = 1
            return
        
        # 5-qadam: Tasodifiy
        i = random.choice(bosh_pozitsiyalar)
        self.taxta[i] = 2
        self.hozirgi_oyinchi = 1
    
    def golib_tekshir(self, oyinchi):
        """G'olib tekshirish - bir to'g'ri chiziqda 3 ta tosh"""
        # Qatorlar
        for satr in range(3):
            if all(self.taxta[satr * 3 + i] == oyinchi for i in range(3)):
                return True
        
        # Ustunlar
        for ustun in range(3):
            if all(self.taxta[i * 3 + ustun] == oyinchi for i in range(3)):
                return True
        
        # Diagonallar
        if all(self.taxta[i * 4] == oyinchi for i in range(3)):
            return True
        
        if all(self.taxta[2 + i * 2] == oyinchi for i in range(3)):
            return True
        
        return False
    
    def chiz(self):
        """O'yinni ekranda chizish"""
        self.oyna.fill(OQRANG)
        
        # Taxtani chizish
        for satr in range(3):
            for ustun in range(3):
                x = ustun * KATAK_OLCHAMI
                y = satr * KATAK_OLCHAMI
                
                # Katak chegarasi
                pygame.draw.rect(self.oyna, QORRANG, (x, y, KATAK_OLCHAMI, KATAK_OLCHAMI), 2)
                
                # Tosh chizish
                indeks = satr * 3 + ustun
                if self.taxta[indeks] != 0:
                    rang = OQ_TOSH if self.taxta[indeks] == 1 else QOR_TOSH
                    markaz_x = x + KATAK_OLCHAMI // 2
                    markaz_y = y + KATAK_OLCHAMI // 2
                    pygame.draw.circle(self.oyna, rang, (markaz_x, markaz_y), 40)
                    
                    # Katak chegarasi
                    pygame.draw.circle(self.oyna, QORRANG, (markaz_x, markaz_y), 40, 2)
        
        # Tugmalar
        tugma_y = OYNA_BALANDLIGI - TUGMA_BALANDLIGI
        
        # Yangi o'yin tugmasi
        pygame.draw.rect(self.oyna, SHERRANG, (10, tugma_y, 280, TUGMA_BALANDLIGI - 5))
        pygame.draw.rect(self.oyna, QORRANG, (10, tugma_y, 280, TUGMA_BALANDLIGI - 5), 2)
        tekst = self.shrift_kichik.render("Yangi O'yin", True, QORRANG)
        self.oyna.blit(tekst, (70, tugma_y + 10))
        
        # Durang tugmasi
        pygame.draw.rect(self.oyna, SHERRANG, (310, tugma_y, 280, TUGMA_BALANDLIGI - 5))
        pygame.draw.rect(self.oyna, QORRANG, (310, tugma_y, 280, TUGMA_BALANDLIGI - 5), 2)
        tekst = self.shrift_kichik.render("Durang", True, QORRANG)
        self.oyna.blit(tekst, (380, tugma_y + 10))
        
        # Holati ko'rsatish
        if self.holati == OyinHolati.OQ_YUTDI:
            tekst = self.shrift_katta.render("OQ TOSHLAR YUTDI!", True, PUSHTI)
        elif self.holati == OyinHolati.QOR_YUTDI:
            tekst = self.shrift_katta.render("QOR TOSHLAR YUTDI!", True, PUSHTI)
        elif self.holati == OyinHolati.DURANG:
            tekst = self.shrift_katta.render("DURANG!", True, SARIQ)
        else:
            rang_nomi = "OQ" if self.hozirgi_oyinchi == 1 else "QOR"
            tekst = self.shrift_kichik.render(f"O'ynayotgan: {rang_nomi} TOSHLAR", True, QORRANG)
        
        self.oyna.blit(tekst, (50, 20))
        
        pygame.display.flip()
    
    def jarayon(self):
        """O'yin jarayoni"""
        while True:
            for hodisa in pygame.event.get():
                if hodisa.type == pygame.QUIT:
                    return False
                
                if hodisa.type == pygame.MOUSEBUTTONDOWN:
                    x, y = hodisa.pos
                    
                    # Tugmalar
                    tugma_y = OYNA_BALANDLIGI - TUGMA_BALANDLIGI
                    
                    # Yangi o'yin tugmasi
                    if 10 <= x <= 290 and tugma_y <= y <= OYNA_BALANDLIGI:
                        self.taxta_reset_qil()
                    
                    # Durang tugmasi
                    elif 310 <= x <= 590 and tugma_y <= y <= OYNA_BALANDLIGI:
                        self.holati = OyinHolati.DURANG
                    
                    # O'yin taxtasi
                    elif self.holati == OyinHolati.DAVOMIY and self.hozirgi_oyinchi == 1:
                        indeks = self.indeksni_topish(x, y)
                        self.tosh_qoy(indeks)
            
            self.chiz()
            self.soat.tick(60)

def main():
    """Asosiy funksiya"""
    oyun = TT3Oyini()
    agar oyun.jarayon() == False:
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main()
