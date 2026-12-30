#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_enero_q1.py — Colmillo Blanco · Plan de contenido (web) · Primera quincena de enero 2027
Mismo formato que la web de Opexai. Uso: python3 build_enero_q1.py

Genera enero-q1.html e index.html. Si en _Contenido/2027/Enero/Primera quincena/ hay piezas finales
(03_enero.png, 08_enero_01.png, 06_enero.mp4, ...), las copia a assets/ y reemplaza el placeholder.
"""
import os, glob, shutil, html as H
from collections import Counter
from PIL import Image

WEB  = os.path.dirname(os.path.abspath(__file__))
CONT = os.path.normpath(os.path.join(WEB, "../../_Contenido/2027/Enero/Primera quincena"))
LOGO = os.path.normpath(os.path.join(WEB, "../../_BrandKit/logo/Logo_Colmillo_Blanco.png"))
IMG, VID = "assets/img", "assets/video"
T = "#ColmilloBlanco #DéjalosATodosContentos"

ESTRATEGIA = [
    ("Objetivo · Semana 1 · Verano y presentación de la marca",
     "Enero es de agua, patio y playa: datos curiosos de temporada, con Kike presentando Colmillo Blanco.",
     "Abre con la sacudida después del agua y sigue con los dientes, dos datos para comentar. Kike presenta Colmillo Blanco y su 29% de proteína, y la semana cierra con lo que hay que saber antes de ir a la playa."),
    ("Objetivo · Semana 2 · Que sepan dónde encontrarnos",
     "Dónde comprar y qué lleva el alimento, intercalado con curiosidades.",
     "Parte con Kike mostrando dónde comprar, sigue con dos razas que se parecen pero tienen historias distintas, vuelve al producto con lo que no lleva la receta y cierra con por qué el perro moja todo cuando toma agua."),
]

P = []
def add(n, dow, fmt, pilar, tema, guion, cap):
    P.append(dict(n=n, dow=dow, fmt=fmt, pilar=pilar, tema=tema, guion=guion, cap=cap))

add(3,"dom","post","Educación canina","Sacudida: en segundos puede sacarse el 70% del agua.",
[("Titular","cv","Sacudida: en segundos puede sacarse el 70% del agua."),
 ("Foto","cs","Un perro mojado en plena sacudida, con las gotas detenidas en el aire, sobre fondo limpio (foto de banco). Textos cortos con una línea hacia el perro."),
 ("Textos con línea","cs","La piel suelta acompaña el giro y lanza el agua más lejos.\n\nUn perro grande se sacude unas 4 veces por segundo.\n\nMientras más chico el animal, más rápido tiene que sacudirse."),
 ("Fuente","cs","Dickerson, Mills y Hu, Journal of the Royal Society Interface, 2012.")],
f"""Sacudida: en segundos puede sacarse el 70% del agua.

Y casi siempre justo cuando estás al lado.

Investigadores de Georgia Tech filmaron en cámara lenta cómo se sacuden los animales con pelo. La piel suelta acompaña el giro y ayuda a lanzar el agua lejos.

No lo hace para mojarte: con el pelo empapado pierde calor, y sacudirse es su forma de secarse rápido.

¿Cuántas veces te ha salpicado este verano? Cuéntanos en los comentarios.

{T} #PerrosDeChile""")

add(4,"lun","post","Tenencia responsable","Dientes: tu perro tiene 42, 10 más que tú.",
[("Titular","cv","Dientes: tu perro tiene 42, 10 más que tú."),
 ("Foto","cs","Primer plano de un perro con la boca abierta y los dientes a la vista, sobre fondo claro (foto de banco). Textos cortos con una línea hacia la boca."),
 ("Textos con línea","cs","Adulto: 42 dientes.\n\nTú: 32.\n\nCachorro: 28 dientes de leche.\n\nLos cambia entre los 3 y los 7 meses."),
 ("Fuente","cs","American Kennel Club.")],
f"""Dientes: tu perro tiene 42, 10 más que tú.

No importa si es chico o grande: el perro adulto tiene 42 dientes, 20 arriba y 22 abajo. Una persona adulta tiene 32.

De cachorro parte con 28 dientes de leche y los va cambiando entre los 3 y los 7 meses.

¿Alguna vez encontraste un diente de leche en la casa? Cuéntanos en los comentarios.

{T}""")

add(6,"mié","reel","Humanización de la marca","Presentación: Colmillo Blanco, 29% de proteína.",
[("Portada","cv","Te presentamos Colmillo Blanco"),
 ("Cómo se arma","cs","Kike a cámara, video vertical, con el saco de Colmillo Blanco al lado y texto en pantalla."),
 ("0–3 seg · Gancho","cs","Kike: \"¿Qué tal? Te presentamos Colmillo Blanco, 29% de proteína.\" Texto: \"29% de proteína\"."),
 ("3–9 seg","cs","Kike: \"Es un alimento en base a carne deshidratada de vacuno, con pescado y pollo.\""),
 ("9–15 seg","cs","Kike: \"Sirve para perros de todas las edades y tamaños. Cambia la porción, no el alimento.\""),
 ("15–20 seg · Cierre","cs","Kike: \"Si todavía no lo conoces, esta es tu invitación.\" Logo y \"Déjalos a todos contentos\"."),
 ("Fuente","cs","colmilloblanco.cl.")],
f"""Presentación: Colmillo Blanco, 29% de proteína.\n\nUn alimento en base a carne deshidratada de vacuno, para todos los perros de la casa, desde el cachorro al senior.

Y no tienes que salir a buscarlo: encuéntralo en Pet Delivery y te lo llevan directo a tu casa.

¿Ya lo conocías? Cuéntanos en los comentarios.\n\n{T} #AltaProteína""")

add(8,"vie","carrusel","Tenencia responsable","¿Playa con tu perro? No en todas.",
[("Slide 1 · Portada","cv","¿Playa con tu perro? No en todas. Revisa la norma de la comuna."),
 ("Slide 2","cs","La regla cambia según la comuna.\n\nPor ejemplo, El Quisco: en espacios públicos exige collar o arnés y correa sostenida por la persona responsable.\n\nLas reglas pueden cambiar según la temporada."),
 ("Slide 3 · Cierre","cs","Antes de salir, revisa esto:\n1. Confirma si puede entrar.\n2. Donde se permita, contrólalo.\n3. Recoge lo que deje.\nGuarda este post para tus vacaciones."),
 ("Fuente","cs","Ordenanza de Tenencia Responsable de Mascotas de El Quisco, artículo 10.")],
f"""¿Playa con tu perro? No en todas.

En Chile no hay una ley nacional sobre perros en la playa: cada comuna puede poner sus reglas.

En El Quisco, por ejemplo, en espacios públicos el perro tiene que ir con collar o arnés y correa.

Antes de partir, revisa la norma de la comuna a la que vas. Y guarda este post para las vacaciones.

{T} #TenenciaResponsable""")

add(11,"lun","carrusel","Razas","Parecidos: se ven iguales, pero no son lo mismo.",
[("Slide 1 · Portada","cv","Parecidos: se ven iguales, pero no son lo mismo."),
 ("Slide 2","cs","Samoyedo.\nViene de Siberia: pastoreaba renos y tiraba trineos.\nEs el más grande de los dos."),
 ("Slide 3 · Cierre","cs","Eskimo Americano.\nNo es esquimal: viene de perros Spitz que llevaron inmigrantes alemanes a Estados Unidos.\n\nSe parezcan o no, para todos los perros, Colmillo Blanco."),
 ("Fuente","cs","American Kennel Club.")],
f"""Parecidos: se ven iguales, pero no son lo mismo.

Los dos son blancos y peludos, pero tienen historias distintas. El Samoyedo viene de Siberia, donde pastoreaba renos y tiraba trineos.

El Eskimo Americano, pese al nombre, desciende de perros Spitz que llevaron inmigrantes alemanes a Estados Unidos. Además, es más chico.

¿Alguna vez confundieron la raza del tuyo? Cuéntanos en los comentarios.

{T}""")

add(13,"mié","post","Nutrición y producto","Receta: Colmillo Blanco no lleva soya ni trigo.",
[("Titular","cv","Receta: Colmillo Blanco no lleva soya ni trigo."),
 ("Foto","cs","El saco al centro con croquetas alrededor (foto del producto ya disponible). Textos cortos con una línea hacia las croquetas."),
 ("Textos con línea","cs","Sin soya.\n\nSin trigo.\n\nEn base a carne deshidratada de vacuno.\n\nCon pescado y pollo."),
 ("Fuente","cs","colmilloblanco.cl.")],
f"""Receta: Colmillo Blanco no lleva soya ni trigo.

Es un alimento en base a carne deshidratada de vacuno, con pescado y pollo, y con 85% de su proteína de origen animal.

Una sola fórmula para todas las edades y tamaños. La porción cambia según cada perro.

¿Tú revisas los ingredientes antes de comprar? Cuéntanos en los comentarios.

Más información en 👉 www.colmilloblanco.cl

{T} #AltaProteína""")

add(10,"dom","reel","Distribución","Dónde comprar: encuentra Colmillo Blanco cerca de ti.",
[("Portada","cv","¿Dónde se compra Colmillo Blanco?"),
 ("Cómo se arma","cs","Kike a cámara, video vertical, más una grabación de pantalla de la web."),
 ("0–3 seg · Gancho","cs","Kike: \"¿Dónde se compra Colmillo Blanco? Te cuento.\" Texto: \"¿Dónde comprar?\"."),
 ("3–9 seg","cs","Kike: \"Estamos en tiendas especializadas de 14 regiones del país.\""),
 ("9–17 seg","cs","En pantalla, la web. Kike: \"Entra a colmilloblanco.cl, anda a Dónde comprar y elige tu región o busca tu comuna.\""),
 ("17–23 seg · Cierre","cs","Kike: \"¿Quieres cotizar? Escríbenos por WhatsApp.\" Texto: \"+56 9 6441 6323\" y logo de Colmillo Blanco."),
 ("Fuente","cs","colmilloblanco.cl.")],
f"""Dónde comprar: encuentra Colmillo Blanco cerca de ti.\n\nLo encuentras en petshops, veterinarias y distribuidores de distintas ciudades.

¿No sabes cuál te queda cerca? Revisa tu punto de venta más cercano en 👉 www.colmilloblanco.cl

Déjalos a todos contentos con un solo alimento.\n\n{T}""")

add(15,"vie","carrusel","Educación canina","Agua: por qué tu perro deja todo mojado cuando toma.",
[("Slide 1 · Portada","cv","Agua: por qué tu perro deja todo mojado cuando toma."),
 ("Slide 2","cs","No puede chupar como tú: sus mejillas no cierran la boca por completo, así que no logra hacer succión."),
 ("Slide 3 · Cierre","cs","Dobla la lengua hacia atrás, la mete en el agua y la saca muy rápido. Se levanta una columna de agua que atrapa al cerrar la boca.\n\nLo que no alcanza, termina en el piso."),
 ("Fuente","cs","Virginia Tech, 2015: video de alta velocidad de 19 perros.")],
f"""Agua: por qué tu perro deja todo mojado cuando toma.

Sus mejillas no cierran la boca por completo, así que no puede succionar. En vez de eso, dobla la lengua hacia atrás y la saca muy rápido del agua.

Eso levanta una columna que alcanza a atrapar al cerrar la boca. El resto queda repartido por el piso.

En verano, déjale siempre agua fresca y a la sombra.

{T} #PerrosDeChile""")

P.sort(key=lambda p: p["n"])

e = lambda s: H.escape(s, quote=False)
FORMATO = {"post": "Imagen única", "carrusel": "Carrusel · 3 slides", "reel": "Reel · ~30s"}
DIA = {"dom": "Dom", "lun": "Lun", "mié": "Mié", "vie": "Vie"}

CSS = """    *, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }

    :root {
      --primary:      #1A2B4A;
      --primary-deep: #12203A;
      --accent:       #C9A84C;
      --accent-pale:  rgba(201,168,76,0.10);
      --ink:          #1C1C1C;
      --muted:        #5C5C5C;
      --bg:           #FCFCFD;
      --surface-soft: #FAF8F3;
      --secondary:    #F4F2ED;
      --border:       #E0DDD6;
      --white:        #FFFFFF;
      --linkedin:     #0A66C2;
      --linkedin-pale:rgba(10,102,194,0.08);
      --warn:         #B5791A;
      --warn-pale:    rgba(181,121,26,0.10);
      --radius:       0.75rem;
      --shadow-soft:  0 1px 3px rgba(26,43,74,0.04), 0 4px 16px rgba(26,43,74,0.04);
    }

    body {
      font-family: 'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif;
      background: var(--bg);
      color: var(--ink);
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
    }
    .heading { font-family: 'Space Grotesk', -apple-system, sans-serif; font-weight: 700; letter-spacing: -0.01em; }

    .nav {
      display: flex; align-items: center; justify-content: space-between;
      padding: 20px 6vw; border-bottom: 1px solid var(--border); background: var(--white);
    }
    .nav-sub { font-size: 12px; color: var(--muted); font-weight: 500; }
    .nav-brand { font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 18px; color: var(--primary); }

    .hero {
      background: radial-gradient(ellipse 80% 60% at 50% -20%, rgba(201,168,76,0.14), transparent 70%), var(--surface-soft);
      padding: 56px 6vw 44px; text-align: center; border-bottom: 1px solid var(--border);
    }
    .badge {
      display: inline-flex; align-items: center; gap: 6px;
      font-size: 12.5px; font-weight: 500; color: var(--primary);
      background: var(--white); border: 1px solid var(--border);
      padding: 7px 16px; border-radius: 999px; margin-bottom: 22px;
      box-shadow: var(--shadow-soft);
    }
    .hero-title { font-size: clamp(1.9rem, 4vw, 2.6rem); color: var(--ink); margin-bottom: 10px; }
    .hero-dates { font-size: 14px; font-weight: 600; color: var(--muted); margin-bottom: 26px; }
    .stats-row { display: flex; justify-content: center; gap: 40px; flex-wrap: wrap; }
    .stat-num { font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 22px; color: var(--primary); }
    .stat-label { font-size: 10.5px; font-weight: 600; letter-spacing: 1px; text-transform: uppercase; color: var(--muted); margin-top: 2px; }

    .resumen {
      background: var(--white); border: 1px solid var(--border); border-radius: var(--radius);
      padding: 32px 36px; margin-top: 44px; box-shadow: var(--shadow-soft);
    }
    .resumen-tag { font-size: 11px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; color: var(--accent); margin-bottom: 12px; }
    .resumen-title { font-size: 20px; margin-bottom: 14px; }
    .resumen-intro { font-size: 14px; color: var(--muted); line-height: 1.7; max-width: 760px; margin-bottom: 26px; }
    .resumen-table { width: 100%; border-collapse: collapse; }
    .resumen-table th {
      text-align: left; font-size: 10px; font-weight: 700; letter-spacing: 1px; text-transform: uppercase;
      color: var(--muted); padding: 0 12px 10px; border-bottom: 1px solid var(--border);
    }
    .resumen-table td { padding: 13px 12px; border-bottom: 1px solid var(--border); font-size: 13.5px; vertical-align: middle; }
    .resumen-table tr:last-child td { border-bottom: none; }
    .resumen-table .rt-week { font-size: 10px; font-weight: 700; color: var(--muted); text-transform: uppercase; white-space: nowrap; }
    .resumen-table .rt-format { color: var(--muted); }
    .resumen-table .rt-title { color: var(--ink); }
    .resumen-subtable + .resumen-subtable { margin-top: 32px; }
    .resumen-subhead {
      display: flex; align-items: center; gap: 8px; margin-bottom: 12px;
      font-size: 12px; font-weight: 700; letter-spacing: 0.5px;
    }
    .resumen-subhead.ig { color: var(--primary); }
    .resumen-subhead.li { color: var(--linkedin); }

    .pending-box {
      margin-top: 26px; background: var(--warn-pale); border: 1px solid rgba(181,121,26,0.25);
      border-radius: 10px; padding: 18px 22px;
    }
    .pending-box .pb-tag { font-size: 10.5px; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; color: var(--warn); margin-bottom: 8px; }
    .pending-box ul { padding-left: 18px; font-size: 13px; color: var(--ink); line-height: 1.7; }

    @media (max-width: 620px) {
      .resumen-table { font-size: 12px; }
    }

    .container { max-width: 1080px; margin: 0 auto; padding: 0 6vw 100px; }

    .sec-head { display: flex; align-items: center; gap: 14px; margin: 60px 0 22px; }
    .sec-num {
      font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 13px; color: var(--white);
      background: var(--primary); width: 26px; height: 26px; border-radius: 8px;
      display: flex; align-items: center; justify-content: center; flex-shrink: 0;
    }
    .sec-label { font-size: 13px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; color: var(--ink); white-space: nowrap; }
    .sec-rule { flex: 1; height: 1px; background: var(--border); }

    .estrategia { background: var(--primary-deep); border-radius: var(--radius); padding: 28px 32px; }
    .estrategia + .estrategia { margin-top: 16px; }
    .estr-tag { font-size: 11px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; color: var(--accent); margin-bottom: 12px; }
    .estr-quote { font-family: 'Space Grotesk', sans-serif; font-weight: 600; font-size: 19px; color: var(--white); line-height: 1.4; max-width: 680px; margin-bottom: 10px; }
    .estr-desc { font-size: 13.5px; color: rgba(255,255,255,0.65); max-width: 660px; line-height: 1.7; }

    .piezas { display: flex; flex-direction: column; gap: 18px; margin-top: 24px; }
    .pieza {
      background: var(--white); border: 1px solid var(--border); border-radius: var(--radius);
      overflow: hidden; box-shadow: var(--shadow-soft);
    }
    .pieza.flagship { border: 1.5px solid var(--accent); }
    .pieza-head {
      display: flex; align-items: center; gap: 12px; padding: 18px 24px;
      background: var(--secondary); border-bottom: 1px solid var(--border);
      flex-wrap: wrap;
    }
    .pieza-day { font-size: 11px; font-weight: 700; letter-spacing: 0.5px; text-transform: uppercase; color: var(--muted); white-space: nowrap; }
    .chip {
      font-size: 11px; font-weight: 700; letter-spacing: .2px;
      padding: 4px 12px; border-radius: 999px; white-space: nowrap; border: 1px solid transparent;
    }
    .chip-linkedin { background: var(--linkedin-pale); color: var(--linkedin); border-color: rgba(10,102,194,0.18); }
    .chip-instagram { background: var(--accent-pale); color: var(--primary); border-color: rgba(201,168,76,0.22); }
    .chip-format { background: var(--white); color: var(--muted); border-color: var(--border); }
    .chip-flagship { background: var(--primary); color: var(--white); }
    .pieza-title { font-family: 'Space Grotesk', sans-serif; font-weight: 600; font-size: 15.5px; color: var(--ink); flex: 1; min-width: 200px; }

    .pieza-body { display: grid; grid-template-columns: 0.85fr 1.15fr; gap: 0; }
    .pcol { padding: 24px 26px; }
    .pcol:first-child { border-right: 1px solid var(--border); }
    .pcol-label { font-size: 10.5px; font-weight: 700; letter-spacing: 1.2px; text-transform: uppercase; color: var(--muted); margin-bottom: 12px; }

    .visual-placeholder {
      width: 100%; border: 1.5px dashed var(--border); border-radius: 10px;
      background: var(--surface-soft); display: flex; flex-direction: column; align-items: center; justify-content: center;
      padding: 20px; text-align: center;
    }
    .visual-placeholder.ratio-45 { aspect-ratio: 4 / 5; }
    .visual-placeholder.ratio-916 { aspect-ratio: 9 / 16; }
    .visual-placeholder p { font-size: 12.5px; color: var(--muted); line-height: 1.6; }
    .visual-placeholder .vp-tag {
      display: block; font-size: 9px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase;
      color: var(--accent); margin-bottom: 10px;
    }
    .visual-placeholder .vp-headline {
      font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 16px; color: var(--ink);
      line-height: 1.35; margin-bottom: 10px;
    }
    .visual-placeholder .vp-desc { font-size: 12px; color: var(--muted); line-height: 1.6; }

    .copy-block { font-size: 14px; color: var(--ink); line-height: 1.75; white-space: pre-line; }
    .copy-guion { font-size: 13.5px; color: var(--ink); line-height: 1.95; }
    .copy-guion b { color: var(--primary); }
    .hashtags {
      margin-top: 16px; padding-top: 14px; border-top: 1px solid var(--border);
      font-size: 12.5px; color: var(--primary); line-height: 1.8; font-weight: 500;
    }
    .nota-ejecucion {
      margin-top: 18px; background: var(--surface-soft); border: 1px solid var(--border);
      border-radius: 8px; padding: 14px 16px; font-size: 12.5px; color: var(--muted); line-height: 1.6;
    }
    .nota-ejecucion b { color: var(--ink); }
    .nota-pendiente {
      margin-top: 14px; background: var(--warn-pale); border: 1px solid rgba(181,121,26,0.25);
      border-radius: 8px; padding: 14px 16px; font-size: 12.5px; color: var(--ink); line-height: 1.6;
    }
    .nota-pendiente b { color: var(--warn); }

    .split-diagram {
      width: 100%; aspect-ratio: 9/16; border-radius: 12px; overflow: hidden; border: 1.5px solid var(--border);
      display: flex; flex-direction: column;
    }
    .split-top, .split-bottom { flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 10px; text-align: center; }
    .split-top { background: var(--primary-deep); color: var(--white); }
    .split-bottom { background: var(--surface-soft); border-top: 2px solid var(--accent); }
    .split-top .st-label, .split-bottom .st-label { font-size: 9px; font-weight: 700; letter-spacing: 1px; text-transform: uppercase; margin-bottom: 6px; }
    .split-top .st-label { color: var(--accent); }
    .split-bottom .st-label { color: var(--primary); }
    .split-top p, .split-bottom p { font-size: 11px; line-height: 1.5; }
    .split-top p { color: rgba(255,255,255,0.85); }
    .split-bottom p { color: var(--muted); }

    @media (max-width: 760px) {
      .pieza-body { grid-template-columns: 1fr; }
      .pcol:first-child { border-right: none; border-bottom: 1px solid var(--border); }
    }
  
    .chip-pilar { background: #FFF7E6; color: #8A6116; border-color: rgba(138,97,22,0.2); }
    .chip-pendiente { background: var(--warn-pale); color: var(--warn); border-color: rgba(181,121,26,0.25); }
    .nav-logo { height: 34px; width: auto; display: block; }
    .visual-placeholder.ratio-11 { aspect-ratio: 1 / 1; }
    .visual-placeholder.media {
      padding: 0; border-style: solid; overflow: hidden; background: var(--white); position: relative;
    }
    .visual-placeholder.media > img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .carousel-track {
      display: flex; width: 100%; height: 100%; overflow-x: auto;
      scroll-snap-type: x mandatory; -webkit-overflow-scrolling: touch;
      scrollbar-width: none; cursor: grab;
    }
    .carousel-track::-webkit-scrollbar { display: none; }
    .carousel-track:active { cursor: grabbing; }
    .carousel-slide { flex: 0 0 100%; height: 100%; scroll-snap-align: start; }
    .carousel-slide img { width: 100%; height: 100%; object-fit: cover; display: block; pointer-events: none; }
    .carousel-dots {
      position: absolute; left: 50%; bottom: 12px; transform: translateX(-50%);
      display: flex; gap: 5px; z-index: 2;
    }
    .carousel-dot { width: 6px; height: 6px; border-radius: 50%; background: rgba(26,43,74,.25); transition: all .2s; cursor: pointer; }
    .carousel-dot.active { background: var(--primary); width: 16px; border-radius: 3px; }
    .copy-guion p + p { margin-top: 10px; }
    .back-link { font-size: 12px; color: var(--muted); text-decoration: none; font-weight: 500; }
    .back-link:hover { color: var(--primary); }

    /* ── RESPONSIVE — celular ─────────────────── */
    @media (max-width: 620px) {
      .nav { padding: 16px; }
      .hero { padding: 40px 16px 32px; }
      .stats-row { gap: 18px 26px; }
      .container { padding: 0 16px 80px; }
      .resumen { padding: 22px 18px; }
      .resumen-table thead { display: none; }
      .resumen-table tr { display: grid; grid-template-columns: auto 1fr; gap: 2px 12px; padding: 12px 0; border-bottom: 1px solid var(--border); }
      .resumen-table tr:last-child { border-bottom: none; }
      .resumen-table td { padding: 0; border: none; }
      .resumen-table td.rt-title { grid-column: 1 / -1; }
      .estrategia { padding: 22px 20px; }
      .estr-quote { font-size: 17px; }
      .pieza-head { padding: 14px 16px; gap: 8px; }
      .pieza-title { min-width: 0; flex-basis: 100%; }
      .pcol { padding: 18px 16px; }
      .sec-label { white-space: normal; }
    }

    /* Colmillo Blanco: el logo es dorado, va sobre azul */
    .nav { background: var(--primary); border-bottom: 3px solid var(--accent); }
    .nav .back-link { color: rgba(255,255,255,0.75); }
    .nav .back-link:hover { color: var(--accent); }
    .nav-logo { height: 46px; }
    .visual-placeholder .vp-desc { white-space: pre-line; }
"""

CAROUSEL_JS = """
<script>
document.querySelectorAll('.carousel').forEach(function (c) {
  var track = c.querySelector('.carousel-track');
  var dots = c.querySelectorAll('.carousel-dot');
  function update() {
    var i = Math.round(track.scrollLeft / track.clientWidth);
    dots.forEach(function (d, j) { d.classList.toggle('active', j === i); });
  }
  track.addEventListener('scroll', update, { passive: true });
  dots.forEach(function (d, j) {
    d.addEventListener('click', function () { track.scrollTo({ left: j * track.clientWidth, behavior: 'smooth' }); });
  });
  update();
});
</script>
"""


def asset_img(path, name):
    rel = f"{IMG}/ene1_{name}.jpg"
    img = Image.open(path).convert("RGB")
    w, h = img.size
    img.resize((1080, round(1080 * h / w)), Image.LANCZOS).save(os.path.join(WEB, rel), "JPEG", quality=86, optimize=True)
    return rel


def finales(p):
    """Diseños finales: finales/DD-01-2027.png (post o portada de reel), DD-01-2027_0X.png (carrusel), DD-01-2027*.mp4 (reel)."""
    base = os.path.join(CONT, "finales", f'{p["n"]:02d}-01-2027')
    if p["fmt"] == "reel":
        v = sorted(glob.glob(base + "*.mp4"))
        if v:
            rel = f"{VID}/ene1_{p['n']:02d}.mp4"
            shutil.copy(v[-1], os.path.join(WEB, rel))
            poster = base + ".png"
            return [rel] + ([asset_img(poster, os.path.basename(base))] if os.path.exists(poster) else [])
    files = sorted(glob.glob(base + ("_0*.png" if p["fmt"] == "carrusel" else ".png")))
    return [asset_img(f, os.path.splitext(os.path.basename(f))[0]) for f in files]


def visual(p, media):
    ratio = "ratio-916" if p["fmt"] == "reel" else "ratio-45"
    g = {s: t for s, _, t in p["guion"]}
    if media and media[0].endswith(".mp4"):
        return (f'<div class="visual-placeholder {ratio} media"><video src="{media[0]}" poster="{"".join(media[1:2])}" controls playsinline preload="metadata" '
                'style="width:100%;height:100%;object-fit:cover;display:block;"></video></div>')
    if media and p["fmt"] == "carrusel" and len(media) < 3:
        falta = "Slide 2: " + g["Slide 2"] + "\n\nSlide 3: " + g["Slide 3 · Cierre"]
        return (f'<div class="visual-placeholder {ratio} media"><img src="{media[0]}" alt="{e(p["tema"])}" loading="lazy"></div>'
                f'<div class="pcol-label" style="margin-top:18px">Láminas 2 y 3 · diseño pendiente</div>'
                f'<div class="copy-block">{e(falta)}</div>')
    if media and len(media) == 1:
        return f'<div class="visual-placeholder {ratio} media"><img src="{media[0]}" alt="{e(p["tema"])}" loading="lazy"></div>'
    if media:
        slides = "".join(f'<div class="carousel-slide"><img src="{s}" alt="Slide {i+1}" loading="lazy"></div>' for i, s in enumerate(media))
        dots = "".join('<span class="carousel-dot"></span>' for _ in media)
        return (f'<div class="visual-placeholder {ratio} media carousel"><div class="carousel-track">{slides}</div>'
                f'<div class="carousel-dots">{dots}</div></div>')
    if p["fmt"] == "reel":
        tag, desc = FORMATO["reel"], g["Cómo se arma"] + " Ver guion al lado."
    elif p["fmt"] == "carrusel":
        tag = FORMATO["carrusel"]
        desc = "Slide 1: portada con el título.\n\nSlide 2: " + g["Slide 2"] + "\n\nSlide 3: " + g["Slide 3 · Cierre"]
    else:
        tag = FORMATO["post"]
        desc = g["Foto"] + "\n\nTextos con línea:\n" + g["Textos con línea"].replace("\n\n", "\n")
    return (f'<div class="visual-placeholder {ratio}"><span class="vp-tag">{e(tag)}</span>'
            f'<div class="vp-headline">{e(p["tema"])}</div><p class="vp-desc">{e(desc)}</p></div>')


def pieza(i, p):
    media = finales(p)
    semana = "Semana 1" if p["n"] <= 9 else "Semana 2"
    cuerpo, tags = p["cap"].rsplit("\n\n", 1)
    if p["fmt"] == "reel" and not any(m.endswith(".mp4") for m in media):
        pendiente = "Video pendiente"
    elif p["fmt"] == "carrusel" and len(media) < 3:
        pendiente = "Láminas 2 y 3 pendientes"
    else:
        pendiente = ""
    head = (f'<div class="pieza-head"><span class="pieza-day">{semana} · {DIA[p["dow"]]} {p["n"]}-ene</span>'
            '<span class="chip chip-instagram">Instagram</span>'
            f'<span class="chip chip-format">{FORMATO[p["fmt"]]}</span>'
            f'<span class="chip chip-pilar">{p["pilar"]}</span>'
            + (f'<span class="chip chip-pendiente">{pendiente}</span>' if pendiente else "")
            + f'<span class="pieza-title">Publicación {i} · "{e(p["tema"])}"</span></div>')
    if p["fmt"] == "reel":
        label = "Portada" if media and not media[0].endswith(".mp4") else "Video"
    else:
        label = "Visual" if media else "Qué mostrar"
    izq = f'<div class="pcol"><div class="pcol-label">{label}</div>{visual(p, media)}</div>'
    der = '<div class="pcol">'
    if p["fmt"] == "reel" and pendiente:
        pasos = [(s, t) for s, _, t in p["guion"] if s not in ("Portada", "Cómo se arma", "Fuente")]
        der += ('<div class="pcol-label">Guion (~30s)</div><div class="copy-guion">'
                + "".join(f'<p><b>{e(s)}.</b> {e(t)}</p>' for s, t in pasos)
                + '</div><div class="pcol-label" style="margin-top:22px">Caption</div>')
    else:
        der += '<div class="pcol-label">Caption</div>'
    der += f'<div class="copy-block">{e(cuerpo)}</div><div class="hashtags">{e(tags)}</div></div>'
    return f'<!-- {p["n"]}/1 -->\n<div class="pieza">\n{head}\n<div class="pieza-body">\n{izq}\n{der}\n</div>\n</div>'


FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">')


def build():
    nf = Counter(p["fmt"] for p in P)
    stats = "".join(f'<div><div class="stat-num">{v}</div><div class="stat-label">{l}</div></div>' for v, l in
                    [(len(P), "Piezas"), (2, "Semanas"), (nf["post"], "Posts"), (nf["carrusel"], "Carruseles"), (nf["reel"], "Reels")])
    rows = "".join(f'<tr><td class="rt-week">Semana {1 if p["n"] <= 9 else 2} · {DIA[p["dow"]]} {p["n"]}</td><td class="rt-format">{FORMATO[p["fmt"]]}</td>'
                   f'<td class="rt-title">"{e(p["tema"])}"</td><td class="rt-format">{p["pilar"]}</td></tr>' for p in P)
    estr = "".join(f'<div class="estrategia"><div class="estr-tag">{e(t)}</div><div class="estr-quote heading">{e(q)}</div>'
                   f'<div class="estr-desc">{e(d)}</div></div>' for t, q, d in ESTRATEGIA)
    piezas = "\n\n".join(pieza(i, p) for i, p in enumerate(P, 1))
    sec = lambda n, l: f'<div class="sec-head"><span class="sec-num">{n}</span><span class="sec-label">{l}</span><span class="sec-rule"></span></div>'
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Colmillo Blanco — Primera quincena de enero 2027</title>
  {FONTS}
  <style>{CSS}  </style>
</head>
<body>

  <header class="nav">
    <a href="index.html"><img class="nav-logo" src="{IMG}/colmillo_logo.png" alt="Colmillo Blanco"></a>
    <a class="back-link" href="index.html">← Todas las quincenas</a>
  </header>

  <section class="hero">
    <span class="badge">Itinerario de contenido · propuesta v1</span>
    <h1 class="hero-title heading">Primera quincena de enero 2027</h1>
    <p class="hero-dates">3 al 15 de enero · Semana 1 y 2</p>
    <div class="stats-row">{stats}</div>
  </section>

  <div class="container">
    <div class="resumen">
      <div class="resumen-tag">Resumen de la quincena</div>
      <div class="resumen-subtable">
        <div class="resumen-subhead ig">Instagram</div>
        <table class="resumen-table">
          <thead><tr><th>Semana</th><th>Formato</th><th>Pieza</th><th>Pilar</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
      </div>
    </div>

    {sec(1, "Estrategia de la quincena")}
    {estr}

    {sec(2, "Instagram — Semana 1 y 2")}
    <div class="piezas">
{piezas}
    </div>
  </div>
{CAROUSEL_JS}
</body>
</html>
"""


QUINCENAS = [
    ("enero-q1.html", "Más reciente", "Primera quincena de enero 2027", "3 – 15 ene · 8 piezas"),
    ("diciembre-q2.html", "Publicada", "Segunda quincena de diciembre 2026", "16 – 31 dic · 8 piezas"),
    ("diciembre-q1.html", "Publicada", "Primera quincena de diciembre 2026", "4 – 15 dic · 8 piezas"),
    ("noviembre-q2.html", "Publicada", "Segunda quincena de noviembre 2026", "17 – 29 nov · 8 piezas"),
]


def build_index():
    cards = "".join(f'<a class="qcard" href="{h}"><div class="label">{l}</div><div class="title">{t}</div><div class="meta">{m}</div></a>'
                    for h, l, t, m in QUINCENAS)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Colmillo Blanco · Plan de contenido</title>
{FONTS}
<style>
  *, *::before, *::after {{ margin: 0; padding: 0; box-sizing: border-box; }}
  :root {{ --primary: #1A2B4A; --accent: #C9A84C; --ink: #1C1C1C; --muted: #5C5C5C; --bg: #FCFCFD; --border: #E0DDD6; --white: #FFFFFF; }}
  body {{ font-family: 'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif; background: var(--bg); color: var(--ink); line-height: 1.6; -webkit-font-smoothing: antialiased; }}
  .header {{ background: var(--primary); padding: 40px 16px 34px; text-align: center; border-bottom: 3px solid var(--accent); }}
  .header img {{ height: 72px; width: auto; margin-bottom: 14px; }}
  .header p {{ font-size: 11px; font-weight: 700; letter-spacing: 2px; text-transform: uppercase; color: rgba(255,255,255,0.7); }}
  .container {{ max-width: 760px; margin: 0 auto; padding: 48px 16px 100px; }}
  .list {{ display: flex; flex-direction: column; gap: 16px; }}
  .qcard {{ display: block; background: var(--white); border: 1px solid var(--border); border-radius: 12px; padding: 24px 28px; text-decoration: none; color: inherit; transition: border-color 0.15s; box-shadow: 0 1px 3px rgba(26,43,74,0.04), 0 4px 16px rgba(26,43,74,0.04); }}
  .qcard:hover {{ border-color: var(--accent); }}
  .qcard .label {{ font-size: 10px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase; color: var(--accent); margin-bottom: 8px; }}
  .qcard .title {{ font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 20px; color: var(--primary); }}
  .qcard .meta {{ font-size: 13px; color: var(--muted); margin-top: 6px; }}
</style>
</head>
<body>
<div class="header"><img src="{IMG}/colmillo_logo.png" alt="Colmillo Blanco"><p>Agencia ERRE — Plan de contenido</p></div>
<div class="container"><div class="list">{cards}</div></div>
</body>
</html>
"""


os.makedirs(os.path.join(WEB, VID), exist_ok=True)
logo = Image.open(LOGO)
logo.thumbnail((600, 600))
logo.save(os.path.join(WEB, IMG, "colmillo_logo.png"))
open(os.path.join(WEB, "enero-q1.html"), "w", encoding="utf-8").write(build())
open(os.path.join(WEB, "index.html"), "w", encoding="utf-8").write(build_index())
print("ok", len(P), "piezas")
