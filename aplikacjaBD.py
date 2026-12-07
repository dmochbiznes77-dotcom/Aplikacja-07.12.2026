

import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# Konfiguracja strony Streamlit
st.set_page_config(page_title="Świąteczna Kartka", layout="centered")
st.title("Interaktywna Kartka Świąteczna 🎅")

# Panel boczny z kontrolkami
st.sidebar.header("Ustawienia Mikołaja")
kolor_skory = st.sidebar.color_picker("Wybierz kolor skóry Mikołaja", "#FFD0A0")
liczba_prezentow = st.sidebar.slider("Liczba prezentów obok worka", min_value=0, max_value=10, value=3)

# Funkcja do rysowania koła
def rysuj_kolo(ax, x, y, r, kolor):
    kolo = patches.Circle((x, y), r, color=kolor)
    ax.add_patch(kolo)

# Funkcja do rysowania prostokąta
def rysuj_prostokat(ax, x, y, szer, wys, kolor):
    prostokat = patches.Rectangle((x, y), szer, wys, color=kolor)
    ax.add_patch(prostokat)

# Generowanie rysunku
fig, ax = plt.subplots(figsize=(10, 10))
ax.set_facecolor("#10294D")
fig.patch.set_facecolor("#10294D")

# Rysowanie choinek w tle
for x in [-4, 4]:
    rysuj_prostokat(ax, x - 0.15, -3, 0.3, 1, "#654321")
    for y in [-2, -1, 0]:
        trojkat = patches.Polygon(
            [(x, y + 1.5), (x - 1, y), (x + 1, y)],
            color="#087A35"
        )
        ax.add_patch(trojkat)

# Rysowanie płatków śniegu (używamy stałego ziarna)
random.seed(42)
for i in range(100):
    xs = random.uniform(-5, 5)
    ys = random.uniform(-5, 5)
    rozmiar = random.uniform(0.02, 0.07)
    kolor_sniegu = "white" if i % 2 == 0 else "#BDEBFF"
    rysuj_kolo(ax, xs, ys, rozmiar, kolor_sniegu)

# Rysowanie worka z prezentami
rysuj_kolo(ax, 2.8, -0.5, 1.1, "#8B4513")
rysuj_kolo(ax, 2.8, 0.5, 0.45, "#A0522D")

# Ozdobna wstążka na worku
rysuj_prostokat(ax, 2.7, -1.4, 0.2, 1.8, "gold")

# Rysowanie prezentów
kolory_prezentow = ["#FF3366", "#33CCFF", "#FFCC00", "#99FF33", "#CC66FF"]
for i in range(liczba_prezentow):
    px = random.uniform(1.8, 3.8)
    py = random.uniform(-3.5, -1.5)
    rozmiar_paczki = random.uniform(0.3, 0.6)
    kolor_paczki = random.choice(kolory_prezentow)
    rysuj_prostokat(ax, px, py, rozmiar_paczki, rozmiar_paczki, kolor_paczki)
    # Wstążka na prezentach
    rysuj_prostokat(ax, px + rozmiar_paczki/2.3, py, rozmiar_paczki/6, rozmiar_paczki, "white")
    rysuj_prostokat(ax, px, py + rozmiar_paczki/2.3, rozmiar_paczki, rozmiar_paczki/6, "white")

# Czerwony strój Mikołaja
rysuj_prostokat(ax, -1.3, -2.5, 2.6, 3.5, "red")

# Biały pas na stroju
rysuj_prostokat(ax, -1.3, -1.5, 2.6, 0.3, "white")

# Czarny pasek
rysuj_prostokat(ax, -1.3, -1.8, 2.6, 0.3, "black")

# Złota klamra
rysuj_prostokat(ax, -0.25, -1.8, 0.5, 0.3, "gold")

# Głowa Mikołaja
rysuj_kolo(ax, 0, 1.7, 1.0, kolor_skory)

# Uszy
rysuj_kolo(ax, -0.95, 1.6, 0.2, kolor_skory)
rysuj_kolo(ax, 0.95, 1.6, 0.2, kolor_skory)

# Oczy
rysuj_kolo(ax, -0.35, 1.9, 0.09, "black")
rysuj_kolo(ax, 0.35, 1.9, 0.09, "black")

# Nos
rysuj_kolo(ax, 0, 1.55, 0.16, "#E67E75")

# Broda
broda = patches.Polygon(
    [(-0.8, 1.3), (-0.7, 0.4), (0, -0.2),
     (0.7, 0.4), (0.8, 1.3), (0.4, 1.1),
     (0, 1.25), (-0.4, 1.1)],
    color="white"
)
ax.add_patch(broda)

# Wąsy
rysuj_kolo(ax, -0.2, 1.35, 0.22, "white")
rysuj_kolo(ax, 0.2, 1.35, 0.22, "white")

# Czapka Mikołaja
czapka = patches.Polygon(
    [(-0.9, 2.3), (0.8, 2.3), (0.5, 3.5)],
    color="red"
)
ax.add_patch(czapka)

# Białe obszycie czapki
rysuj_prostokat(ax, -0.95, 2.25, 1.9, 0.25, "white")

# Pompon na czapce
rysuj_kolo(ax, 0.5, 3.5, 0.22, "white")

# Ręce
ramie_lewe = patches.FancyBboxPatch(
    (-2.1, -0.5), 1.0, 0.35,
    boxstyle="round,pad=0.1,rounding_size=0.2",
    color="red"
)
ax.add_patch(ramie_lewe)

ramie_prawe = patches.FancyBboxPatch(
    (1.1, -0.5), 1.0, 0.35,
    boxstyle="round,pad=0.1,rounding_size=0.2",
    color="red"
)
ax.add_patch(ramie_prawe)

# Mankiety
rysuj_prostokat(ax, -2.0, -0.65, 0.35, 0.3, "white")
rysuj_prostokat(ax, 1.65, -0.65, 0.35, 0.3, "white")

# Dłonie
rysuj_kolo(ax, -2.1, -0.5, 0.22, kolor_skory)
rysuj_kolo(ax, 2.1, -0.5, 0.22, kolor_skory)

# Nogi
rysuj_prostokat(ax, -0.9, -3.2, 0.75, 0.9, "red")
rysuj_prostokat(ax, 0.15, -3.2, 0.75, 0.9, "red")

# Buty
rysuj_kolo(ax, -0.5, -3.3, 0.4, "black")
rysuj_kolo(ax, 0.5, -3.3, 0.4, "black")

# Białe futerko przy butach
rysuj_prostokat(ax, -0.9, -2.9, 0.75, 0.2, "white")
rysuj_prostokat(ax, 0.15, -2.9, 0.75, 0.2, "white")

# Dodatkowe rękawiczki
rysuj_kolo(ax, -1.5, -0.5, 0.22, kolor_skory)
rysuj_kolo(ax, 1.5, -0.5, 0.22, kolor_skory)

# Napis
ax.text(0, 4.3, "WESOŁYCH ŚWIĄT!",
        fontsize=22, color="gold",
        ha="center", fontweight="bold")

ax.set_xlim(-5, 5)
ax.set_ylim(-5, 5)
ax.set_aspect("equal")
ax.axis("off")

st.pyplot(fig)
