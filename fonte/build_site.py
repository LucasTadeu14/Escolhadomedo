import sys, html
sys.path.insert(0, '/home/claude/v2')
from arte import *
from PIL import Image

HOT = 'https://hotmart.com/pt-br/marketplace/produtos/terror-com-ia-do-zero-ao-primeiro-video/L108363107A'
IG = 'https://www.instagram.com/escolhadomedo'
YT = 'https://www.youtube.com/@EscolhaDoMedo'
TT = 'https://www.tiktok.com/@escolhadomedo'
PRECO = 'R$ 57,89'
OUT = '/home/claude/v2/site/'

# ---------------------------------------------------------------- ícones
ICO = {
 'ig': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.6" fill="currentColor"/></svg>',
 'tt': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.4 2.6 2.2 4.4 5 4.6"/></svg>',
 'yt': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10 9.5v5l4.5-2.5z" fill="currentColor"/></svg>',
 'seta': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'alerta': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l10 18H2L12 3z"/><path d="M12 10v5"/><circle cx="12" cy="18" r="0.6" fill="currentColor"/></svg>',
 'somon': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/></svg>',
 'somoff': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M17 9l5 6M22 9l-5 6"/></svg>',
 'play': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>',
}
def redes():
    return (f'<div class="redes"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram @escolhadomedo">{ICO["ig"]}</a>'
            f'<a href="{TT}" target="_blank" rel="noopener" aria-label="TikTok @escolhadomedo">{ICO["tt"]}</a>'
            f'<a href="{YT}" target="_blank" rel="noopener" aria-label="YouTube Escolha do Medo">{ICO["yt"]}</a></div>')

# ---------------------------------------------------------------- vulto (o mesmo do vídeo de divulgação)
VULTO = '''<g fill="#040306" stroke="#C9D6FF" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round">
<path d="M90 250 L84 512 L74 516 L90 518 L94 252 Z"/><path d="M110 250 L118 512 L128 516 L112 518 L106 252 Z"/>
<path d="M74 100 L52 240 L44 380 L52 382 L62 244 L82 112 Z"/><path d="M48 378 L34 436 M48 380 L44 444 M50 380 L54 446 M52 378 L64 432" fill="none"/>
<path d="M126 100 L150 236 L158 386 L150 388 L140 240 L118 112 Z"/><path d="M154 384 L140 438 M154 386 L152 450 M156 386 L162 448 M156 384 L170 434" fill="none"/>
<path d="M72 98 Q100 86 128 98 L118 200 Q112 236 112 256 L88 256 Q88 236 82 200 Z"/><path d="M94 92 L96 74 L106 74 L106 92 Z"/>
<ellipse cx="103" cy="46" rx="22" ry="31" transform="rotate(-10 103 46)"/></g>
<g class="olhosv" fill="#fff"><ellipse cx="94" cy="44" rx="5.5" ry="3.6" transform="rotate(-10 94 44)"/><ellipse cx="112" cy="41" rx="5.5" ry="3.6" transform="rotate(-10 112 41)"/></g>'''

# ---------------------------------------------------------------- HERO (1600x900)
fp, ff = cerca(range(640, 1200, 74), 822, 62, 4)
hero_svg = f'''<svg class="cena" viewBox="0 0 1600 900" preserveAspectRatio="xMaxYMax slice" aria-hidden="true">
<defs>
 <radialGradient id="hLuz"><stop offset="0" stop-color="#F2B84B" stop-opacity=".55"/><stop offset="1" stop-color="#F2B84B" stop-opacity="0"/></radialGradient>
 <radialGradient id="hOlho"><stop offset="0" stop-color="#F2C14E" stop-opacity=".7"/><stop offset="1" stop-color="#F2C14E" stop-opacity="0"/></radialGradient>
</defs>
<g class="pl estrelas-h" data-d=".04" fill="#EDE7DA">{estrelas(1600, 900, 120, 11, .55)}</g>
<g class="pl" data-d=".08"><path d="M-200,640 C200,598 380,622 560,600 C760,578 900,612 1100,590 C1300,570 1450,600 1800,585 L1800,1000 L-200,1000Z" fill="#111730"/></g>
<g class="pl" data-d=".16"><path d="{fileira(-150, 1750, 648, 38, 96, .42, 78, 3, 10)}" fill="#0C1124"/></g>
<g class="pl" data-d=".3">
 <g class="olhos-h" style="animation-delay:1.5s"><ellipse cx="1010" cy="652" rx="12" ry="9" fill="url(#hOlho)"/><ellipse cx="1005" cy="652" rx="2.6" ry="1.9" fill="#F7D27A"/><ellipse cx="1015" cy="652" rx="2.6" ry="1.9" fill="#F7D27A"/></g>
 <path d="M760,730 C960,664 1120,642 1262,634 C1400,627 1520,640 1800,652 L1800,1000 L760,1000Z" fill="#090C19" stroke="#1B2546" stroke-width="1.5"/>
 <g stroke="#090C19">{arvore_seca(1092, 694, 250, 9, 7)}</g>
 <ellipse cx="1234" cy="580" rx="90" ry="76" fill="url(#hLuz)" class="janela-brilho"/>
 <g fill="#070A14" stroke="#24315C" stroke-width="1.6" stroke-linejoin="round">
  <path d="M1332,505 L1332,470 L1354,470 L1354,518Z"/>
  <path d="M1192,642 L1192,540 L1368,540 L1368,642Z"/>
  <path d="M1168,550 L1280,458 L1394,550 L1380,556 L1280,474 L1182,556Z"/>
 </g>
 <rect x="1214" y="558" width="40" height="44" fill="#F2B84B" class="janela-acesa"/>
 <g class="rosto-janela"><ellipse cx="1236" cy="592" rx="13" ry="17" fill="#050407"/><ellipse cx="1231" cy="587" rx="3.2" ry="2.2" fill="#fff"/><ellipse cx="1242" cy="587" rx="3.2" ry="2.2" fill="#fff"/></g>
 <path d="M1234,558 V602 M1214,580 H1254" stroke="#3A2410" stroke-width="3"/>
 <rect x="1214" y="558" width="7" height="44" fill="#6B2A18" opacity=".7"/><rect x="1247" y="558" width="7" height="44" fill="#6B2A18" opacity=".7"/>
 <rect x="1300" y="562" width="38" height="40" fill="#0E1324" stroke="#24315C" stroke-width="1.5"/>
 <rect x="1264" y="594" width="24" height="48" fill="#04060B"/>
</g>
<g class="pl" data-d=".5"><path d="{fileira(1380, 1760, 770, 170, 270, .4, 7, 11)}" fill="#060811"/>
 <g class="olhos-h" style="animation-delay:3s"><ellipse cx="1468" cy="722" rx="16" ry="12" fill="url(#hOlho)"/><ellipse cx="1462" cy="722" rx="3.4" ry="2.4" fill="#F7D27A"/><ellipse cx="1475" cy="722" rx="3.4" ry="2.4" fill="#F7D27A"/></g>
</g>
<g class="pl" data-d=".85"><path d="{fileira(-80, 560, 910, 400, 640, .38, 9, 5)}" fill="#040509"/>
 
</g>
<g class="pl" data-d="1">
 <path d="M-200,836 C300,806 600,820 900,806 C1150,796 1400,818 1800,806 L1800,1000 L-200,1000Z" fill="#030407"/>
 <g fill="#030407">{fp}</g><path d="{ff}" stroke="#0E1220" stroke-width="1.4" fill="none"/>
 <path d="{grama(-100, 1700, 826, 120, 8, 22)}" stroke="#030407" stroke-width="2.2" fill="none"/>
</g>
</svg>'''

# ---------------------------------------------------------------- VITRINE 2D/2.5D (1000x1000)
cp, cf = cerca(range(700, 1060, 58), 792, 56, 9)
L = {}
L['ceu'] = f'''<rect x="-1200" y="-1200" width="3400" height="3400" fill="#141A33"/>
<rect x="-1200" y="-1200" width="3400" height="3400" fill="url(#vCeu)" class="fx"/>
<g fill="#EDE7DA">{estrelas(2200, 1300, 150, 21, .55).replace('cx="', 'cx="-600+')}</g>
<circle cx="655" cy="330" r="150" fill="url(#vLuaG)" class="fx"/>
<circle cx="655" cy="330" r="36" fill="#ECE6D8"/>'''
L['ceu'] = L['ceu'].replace('cx="-600+', 'data-x="')  # corrigido abaixo
import re
def fix_stars(s):
    return re.sub(r'data-x="([0-9.]+)"', lambda m: f'cx="{float(m.group(1))-600:.1f}"', s)
L['ceu'] = fix_stars(L['ceu'])
L['colinas'] = f'''<path d="M-600,650 C150,606 300,640 450,615 C600,592 800,630 1600,600 L1600,1600 L-600,1600Z" fill="#10152B"/>
<path d="{fileira(-600, 1600, 655, 30, 74, .45, 70, 21, 8)}" fill="#0D1124"/>'''
L['casa'] = f'''<path d="M150,700 C380,640 520,632 680,640 C800,646 900,670 1600,690 L1600,1600 L150,1600Z" fill="#0B0F1E" stroke="#1B2546" stroke-width="1.5"/>
<ellipse cx="486" cy="585" rx="95" ry="80" fill="url(#vLuz)" class="fx"/>
<g fill="#070A14" stroke="#24315C" stroke-width="2" stroke-linejoin="round">
 <path d="M578,505 L578,474 L598,474 L598,520Z"/><path d="M440,646 L440,542 L602,542 L602,646Z"/><path d="M418,550 L520,468 L624,550 L610,556 L520,484 L432,556Z"/></g>
<rect x="468" y="566" width="36" height="38" fill="#F2B84B"/><path d="M486,566 V604 M468,585 H504" stroke="#3A2410" stroke-width="3"/>
<rect x="545" y="596" width="26" height="50" fill="#04060B"/>'''
L['arvore'] = f'<g stroke="#080B15">{arvore_seca(330, 760, 320, 12, 9)}</g>'
L['menino'] = '''<circle cx="662" cy="712" r="150" fill="url(#vLamp)" class="fx"/>
<ellipse cx="640" cy="776" rx="140" ry="24" fill="url(#vLampChao)" class="fx"/>
<rect x="590" y="712" width="11" height="60" rx="4" fill="#26304A"/><rect x="606" y="712" width="11" height="60" rx="4" fill="#2C3756"/>
<ellipse cx="597" cy="773" rx="10" ry="5" fill="#15151A"/><ellipse cx="614" cy="773" rx="10" ry="5" fill="#15151A"/>
<path d="M590,662 L584,712" stroke="#2F3C59" stroke-width="11" stroke-linecap="round"/>
<rect x="582" y="646" width="44" height="72" rx="12" fill="#3B4A6B"/>
<path d="M584,650 Q605,640 626,650 L626,662 Q605,652 584,662Z" fill="#2F3C59"/>
<path d="M620,662 Q640,684 656,694" stroke="#34405E" stroke-width="11" stroke-linecap="round" fill="none"/>
<circle cx="658" cy="696" r="6" fill="#B97A52"/>
<path d="M652,700 Q660,688 668,700" stroke="#1a1a1a" stroke-width="2.5" fill="none"/>
<rect x="651" y="700" width="18" height="24" rx="3" fill="#1E1B18"/><rect x="654" y="704" width="12" height="15" rx="2" fill="#F7C25A"/>
<rect x="598" y="634" width="12" height="16" fill="#A66B45"/>
<circle cx="606" cy="616" r="22" fill="#B97A52"/>
<path d="M584,616 C583,596 600,589 612,591 C627,593 633,606 629,613 C616,604 600,606 586,621Z" fill="#1F1714"/>
<ellipse cx="619" cy="617" rx="2.6" ry="3.3" fill="#141414"/>'''
L['chao'] = f'''<path d="M-600,772 C200,745 420,760 600,752 C780,744 900,770 1600,760 L1600,1600 L-600,1600Z" fill="#05070D"/>
<g fill="#05070D" stroke="#141A2C" stroke-width="1">{cp}</g><path d="{cf}" stroke="#141A2C" stroke-width="1.4" fill="none"/>
<path d="{grama(-500, 1500, 778, 110, 3, 20)}" stroke="#05070D" stroke-width="2.4" fill="none"/>'''
L['nevoa'] = '''<g class="fx"><ellipse class="deriva" cx="420" cy="760" rx="520" ry="46" fill="url(#vNev)"/><ellipse class="deriva d2" cx="760" cy="815" rx="560" ry="52" fill="url(#vNev)"/></g>'''
DEFS = '''<defs>
<linearGradient id="vCeu" x1="0" y1="0" x2="0" y2="1"><stop offset=".28" stop-color="#05070F"/><stop offset=".5" stop-color="#101530"/><stop offset=".62" stop-color="#3A1520"/></linearGradient>
<radialGradient id="vLuaG"><stop offset="0" stop-color="#ECE6D8" stop-opacity=".35"/><stop offset="1" stop-color="#ECE6D8" stop-opacity="0"/></radialGradient>
<radialGradient id="vLuz"><stop offset="0" stop-color="#F2B84B" stop-opacity=".6"/><stop offset="1" stop-color="#F2B84B" stop-opacity="0"/></radialGradient>
<radialGradient id="vLamp"><stop offset="0" stop-color="#F7C25A" stop-opacity=".55"/><stop offset=".4" stop-color="#F2B84B" stop-opacity=".18"/><stop offset="1" stop-color="#F2B84B" stop-opacity="0"/></radialGradient>
<radialGradient id="vLampChao"><stop offset="0" stop-color="#F2B84B" stop-opacity=".4"/><stop offset="1" stop-color="#F2B84B" stop-opacity="0"/></radialGradient>
<radialGradient id="vNev"><stop offset="0" stop-color="#9AA3C4" stop-opacity=".22"/><stop offset="1" stop-color="#9AA3C4" stop-opacity="0"/></radialGradient>
</defs>'''
ZS = {'ceu': -1400, 'colinas': -900, 'casa': -560, 'arvore': -320, 'menino': -120, 'chao': 60, 'nevoa': 160}
camadas = ''
for i, (k, z) in enumerate(ZS.items()):
    camadas += f'<svg class="lay" data-z="{z}" viewBox="0 0 1000 1000" overflow="visible" aria-hidden="true">{DEFS if i == 0 else ""}{L[k]}</svg>'
# os gradientes precisam existir em cada svg (ids são globais no documento, então um defs basta)

# ---------------------------------------------------------------- CORREDOR 3D
CW, CH, CL = 560, 460, 3400
portas_e = ''.join(f'<i class="porta" style="left:{z}px"></i>' for z in range(380, CL - 400, 720))
portas_d = ''.join(f'<i class="porta" style="left:{z}px"></i>' for z in range(740, CL - 400, 720))
lampadas = ''.join(f'<i class="lamp" data-i="{n}" style="top:{z}px"></i>' for n, z in enumerate(range(260, CL - 200, 560)))
luzes_chao = ''.join(f'<i class="poca" data-i="{n}" style="top:{z - 110}px"></i>' for n, z in enumerate(range(260, CL - 200, 560)))
neblinas = ''.join(f'<i class="neb" data-z="{z}" style="transform:translate3d({-CW//2 - 200}px,{-CH//2 - 200}px,{-z}px)"></i>' for z in range(500, CL, 420))
corredor = f'''<div class="corredor" aria-hidden="true"><div class="mundo" id="mundo">
 <div class="pl3 chao3" style="width:{CW}px;height:{CL}px;transform:translate3d({-CW//2}px,{CH//2}px,0) rotateX(-90deg)">{luzes_chao}</div>
 <div class="pl3 teto3" style="width:{CW}px;height:{CL}px;transform:translate3d({-CW//2}px,{-CH//2}px,0) rotateX(-90deg)">{lampadas}</div>
 <div class="pl3 parede3" style="width:{CL}px;height:{CH}px;transform:translate3d({-CW//2}px,{-CH//2}px,0) rotateY(90deg)">{portas_e}</div>
 <div class="pl3 parede3" style="width:{CL}px;height:{CH}px;transform:translate3d({CW//2}px,{-CH//2}px,0) rotateY(90deg)">{portas_d}</div>
 {neblinas}
 <div class="pl3 fundo3" style="width:{CW}px;height:{CH}px;transform:translate3d({-CW//2}px,{-CH//2}px,{-CL}px)">
   <div class="vao"><svg class="figura" viewBox="0 0 200 520">{VULTO}</svg></div>
 </div>
</div><div class="pov"></div></div>'''

# ---------------------------------------------------------------- INTRO: janela
estrelas_jan = estrelas(300, 360, 18, 4, .5)
janela = f'''<svg class="janela" viewBox="0 0 300 360" aria-hidden="true">
<defs><linearGradient id="jNoite" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070A1C"/><stop offset=".7" stop-color="#151A3A"/><stop offset="1" stop-color="#3A1520"/></linearGradient>
<radialGradient id="jOlho"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
<rect x="0" y="0" width="300" height="360" rx="6" fill="#20150F"/>
<rect x="18" y="18" width="264" height="324" fill="url(#jNoite)"/>
<g fill="#EDE7DA">{estrelas_jan}</g><circle cx="222" cy="72" r="17" fill="#ECE6D8"/>
<path d="{fileira(10, 290, 344, 40, 90, .45, 9, 2)}" fill="#05070D"/>
<g class="rostoj"><ellipse cx="150" cy="205" rx="98" ry="124" fill="#040306" stroke="#C9D6FF" stroke-width="3"/>
 <circle cx="112" cy="188" r="34" fill="url(#jOlho)" opacity=".5"/><circle cx="188" cy="188" r="34" fill="url(#jOlho)" opacity=".5"/>
 <ellipse cx="112" cy="188" rx="22" ry="12" fill="#F4F6FF"/><ellipse cx="188" cy="188" rx="22" ry="12" fill="#F4F6FF"/>
 <path d="M92,250 Q150,292 208,250 Q150,272 92,250Z" fill="#E8EBF5"/></g>
<g class="sombraj"><path d="M40,350 L46,170 Q40,120 70,112 Q60,90 72,74 Q92,62 104,80 Q112,98 98,114 Q126,124 122,170 L128,350Z" fill="#000" opacity=".8"/></g>
<rect x="147" y="18" width="7" height="324" fill="#20150F"/><rect x="18" y="176" width="264" height="7" fill="#20150F"/>
<g class="cortina ce"><path d="M18,18 L154,18 L150,342 L18,342Z" fill="#4A1418"/><path d="M42,18 V342 M70,18 V342 M98,18 V342 M126,18 V342" stroke="#2E0B0E" stroke-width="5" opacity=".7"/></g>
<g class="cortina cd"><path d="M146,18 L282,18 L282,342 L150,342Z" fill="#4A1418"/><path d="M174,18 V342 M202,18 V342 M230,18 V342 M258,18 V342" stroke="#2E0B0E" stroke-width="5" opacity=".7"/></g>
<rect x="8" y="338" width="284" height="14" rx="3" fill="#2A1C14"/>
</svg>'''

# ---------------------------------------------------------------- KIT (fileiras no tamanho original)
FIL = [('a', 'Criaturas', 1, 64), ('b', 'Cenários', -1, 46), ('c', 'Personagens', 1, 58), ('d', 'Objetos', -1, 62), ('e', 'Lendas', 1, 66), ('f', 'E muito mais', -1, 80)]
fileiras = ''
for k, nome, dirc, dur in FIL:
    w, h = Image.open(OUT + f'kit-{k}.webp').size
    cls = 'fila baixa' if k == 'd' else 'fila'
    fileiras += (f'<div class="{cls}" style="--dur:{dur}s;--dir:{"normal" if dirc > 0 else "reverse"}"><span class="etq">{nome}</span>'
                 f'<div class="trilho"><img src="kit-{k}.webp" width="{w}" height="{h}" alt="" loading="lazy" decoding="async">'
                 f'<img src="kit-{k}.webp" width="{w}" height="{h}" alt="" loading="lazy" decoding="async"></div></div>')
LENDAS = ['Curupira', 'Saci', 'Mula sem cabeça', 'Boitatá', 'Iara', 'Matinta Pereira', 'Pisadeira', 'Corpo-seco', 'Caipora', 'Mapinguari', 'Cabeça de Cuia', 'Boto', 'Comadre Fulozinha', 'Papa-figo', 'Lobisomem', 'Cobra Grande', 'Loira do banheiro', 'Homem do saco', 'Alma penada', 'Porca dos sete leitões']

FAQ = [
 ('Preciso pagar alguma assinatura?', f'Sim. Você precisa de uma assinatura paga de uma IA, que é quem produz os vídeos. Ela não está inclusa nos {PRECO} e é contratada à parte, direto no site da IA que você escolher. O método funciona com as principais IAs do mercado. Os programas que ela usa para animar, narrar e montar o vídeo são gratuitos.'),
 ('Preciso saber programar ou desenhar?', 'Não. A IA escreve e roda tudo. Você monta o estúdio uma vez seguindo o passo a passo e depois conversa com ela em português.'),
 ('Preciso de um computador bom?', 'Não. Dá pra fazer no computador ou direto na nuvem da IA, sem computador nenhum, até pelo celular.'),
 ('Como recebo o acesso?', 'A compra é feita pela Hotmart. Assim que o pagamento é aprovado, o acesso chega no seu e-mail.'),
]
faq = ''.join(f'<details{" open" if i == 0 else ""}><summary>{p}<span aria-hidden="true"></span></summary><p>{r}</p></details>' for i, (p, r) in enumerate(FAQ))

tpl = open('/home/claude/v2/template.html', encoding='utf-8').read()
rep = {
 '%%HERO%%': hero_svg, '%%CAMADAS%%': camadas, '%%CORREDOR%%': corredor, '%%JANELA%%': janela,
 '%%FILEIRAS%%': fileiras, '%%LENDAS%%': ' <i>·</i> '.join(LENDAS), '%%FAQ%%': faq,
 '%%HOT%%': HOT, '%%PRECO%%': PRECO, '%%REDES%%': redes(), '%%BARRAS%%': codigo_barras(7),
 '%%SETA%%': ICO['seta'], '%%ALERTA%%': ICO['alerta'], '%%SOMON%%': ICO['somon'], '%%SOMOFF%%': ICO['somoff'], '%%PLAY%%': ICO['play'],
 '%%CL%%': str(CL),
}
for a, b in rep.items():
    tpl = tpl.replace(a, b)
assert '%%' not in tpl, re.findall(r'%%\w+%%', tpl)
open(OUT + 'index.html', 'w', encoding='utf-8').write(tpl)
print('ok', len(tpl) // 1024, 'KB')
