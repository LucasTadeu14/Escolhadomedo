import html
HOT = 'https://hotmart.com/pt-br/marketplace/produtos/terror-com-ia-do-zero-ao-primeiro-video/L108363107A'
IG = 'https://www.instagram.com/escolhadomedo'
YT = 'https://www.youtube.com/@EscolhaDoMedo'
TT = 'https://www.tiktok.com/@escolhadomedo'
PRECO = 'R$ 57,89'

GRUPOS = [
    ('lendas', 'Lendas brasileiras', 'Curupira, Saci, Mula sem cabeça, Boitatá, Iara, Matinta Pereira, Pisadeira, Corpo-seco, Caipora, Mapinguari e muitas outras.', '1 / 1', [
        ('c_curupira', 'Curupira'), ('c_mula_sem_cabeca', 'Mula sem cabeça'), ('c_boitata', 'Boitatá'), ('c_iara', 'Iara'),
        ('c_matinta_pereira', 'Matinta Pereira'), ('c_pisadeira', 'Pisadeira'), ('c_corpo_seco', 'Corpo-seco'), ('c_lobisomem', 'Lobisomem')]),
    ('criaturas', 'Criaturas', 'Vultos, aparições e coisas escondidas, com olhos que brilham no escuro.', '1 / 1', [
        ('c_vulto_alto', 'Vulto alto'), ('c_mulher_branco', 'Mulher de branco'), ('c_olhos_mato', 'Olhos no mato'), ('c_visitante_3h', 'Visitante das 3h'),
        ('c_cachorro_grande', 'Cachorro grande'), ('c_gigante_neblina', 'Gigante na neblina'), ('c_crianca_olhando', 'Criança olhando'), ('c_embaixo_cama', 'Embaixo da cama')]),
    ('cenarios', 'Cenários', 'Lugares prontos e iluminados, já no formato vertical.', '9 / 15', [
        ('s_quarto_roca', 'Quarto da roça'), ('s_porao', 'Porão'), ('s_corredor_casa', 'Corredor de casa'), ('s_sala_aula', 'Sala de aula'),
        ('s_corredor_escola', 'Corredor da escola'), ('s_corredor_hospital', 'Corredor de hospital'), ('s_igreja', 'Igreja'), ('s_vagao_trem', 'Vagão de trem')]),
    ('pessoas', 'Personagens', 'Gente comum do Brasil, com poses, expressões e closes.', '1 / 1', [
        ('p_menino_vela', 'Menino com vela'), ('p_benzedeira', 'Benzedeira'), ('p_correndo', 'Correndo em pânico'), ('p_policial', 'Policial com lanterna'),
        ('p_duo_avo_neto', 'Avó e neto'), ('p_noiva_velha', 'Noiva velha'), ('p_close_pavor', 'Close: pavor'), ('p_close_grito', 'Close: grito')]),
    ('objetos', 'Objetos', 'O que acende, o que toca, o que range e o que não devia estar ali.', '1 / 1', [
        ('o_lampiao', 'Lampião'), ('o_tv_chiado', 'TV chiando'), ('o_espelho_vulto', 'Espelho com vulto'), ('o_boneca_velha', 'Boneca de pano'),
        ('o_cadeira_balanco', 'Cadeira de balanço'), ('o_porta_luz', 'Porta entreaberta'), ('o_caixa_musica', 'Caixa de música'), ('o_foto_riscada', 'Foto riscada')]),
]

FAQ = [
    ('Preciso pagar alguma assinatura?', f'Sim. Você precisa de uma assinatura paga do Claude, a IA que produz os vídeos. Ela não está inclusa nos {PRECO} e é contratada à parte, direto no site do Claude. Os programas que ela usa para animar, narrar e montar o vídeo são gratuitos.'),
    ('Preciso saber programar?', 'Não. A IA escreve e roda tudo. Você monta o estúdio uma vez seguindo o passo a passo e depois conversa com ela em português.'),
    ('Preciso de um computador bom?', 'Não. Dá pra fazer no computador ou direto na nuvem do Claude, sem computador nenhum, até pelo celular.'),
    ('Como recebo o acesso?', 'A compra é feita pela Hotmart. Assim que o pagamento é aprovado, o acesso chega no seu e-mail.'),
]

HERO_CRIATURAS = ['c_vulto_alto', 'c_curupira', 'c_mulher_branco', 'c_mula_sem_cabeca', 'c_visitante_3h', 'c_boitata', 'c_iara', 'c_lobisomem', 'c_matinta_pereira']
FILME = ['c_vulto_alto', 's_porao', 'c_curupira', 'o_espelho_vulto', 'c_mulher_branco', 's_corredor_hospital', 'c_mula_sem_cabeca', 'p_menino_vela', 'c_visitante_3h', 's_igreja', 'c_boitata', 'o_boneca_velha', 'c_iara', 's_vagao_trem', 'c_lobisomem', 'p_close_pavor']

ICO = {
    'ig': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.6" fill="currentColor"/></svg>',
    'tt': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.4 2.6 2.2 4.4 5 4.6"/></svg>',
    'yt': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10 9.5v5l4.5-2.5z" fill="currentColor"/></svg>',
    'seta': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    'alerta': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l10 18H2L12 3z"/><path d="M12 10v5"/><circle cx="12" cy="18" r="0.6" fill="currentColor"/></svg>',
}

def redes(cls='redes'):
    return (f'<div class="{cls}">'
            f'<a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram @escolhadomedo">{ICO["ig"]}</a>'
            f'<a href="{TT}" target="_blank" rel="noopener" aria-label="TikTok @escolhadomedo">{ICO["tt"]}</a>'
            f'<a href="{YT}" target="_blank" rel="noopener" aria-label="YouTube Escolha do Medo">{ICO["yt"]}</a></div>')

hero_imgs = ''.join(f'<img src="img/{n}.jpg" alt="" style="--i:{i}">' for i, n in enumerate(HERO_CRIATURAS))
filme = ''.join(f'<img src="img/{n}.jpg" alt="" loading="lazy">' for n in FILME + FILME)
abas = ''.join(f'<button type="button" role="tab" class="aba{" on" if i == 0 else ""}" data-aba="{k}" aria-selected="{"true" if i == 0 else "false"}">{nome}</button>' for i, (k, nome, _, _, _) in enumerate(GRUPOS))
descs = ''.join(f'<p class="desc" data-desc="{k}"{"" if i == 0 else " hidden"}>{d}</p>' for i, (k, _, d, _, _) in enumerate(GRUPOS))
gal = ''
for i, (k, _, _, ratio, itens) in enumerate(GRUPOS):
    for f, nome in itens:
        gal += (f'<figure data-grupo="{k}"{"" if i == 0 else " hidden"} style="--r:{ratio}">'
                f'<img src="img/{f}.jpg" alt="{html.escape(nome)}, peça do kit" loading="lazy"><figcaption>{nome}</figcaption></figure>')
faq = ''.join(f'<details{" open" if i == 0 else ""}><summary>{p}<span aria-hidden="true"></span></summary><p>{r}</p></details>' for i, (p, r) in enumerate(FAQ))

page = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Terror com IA: do zero ao primeiro vídeo · Escolha do Medo</title>
<meta name="description" content="Você escreve a ideia e a IA monta a animação de terror com você: roteiro, cenário, personagem, voz e som. Em 2D, 2.5D ou 3D. Kit com +500 peças.">
<meta property="og:title" content="Terror com IA: do zero ao primeiro vídeo">
<meta property="og:description" content="O método do canal Escolha do Medo: +20 milhões de views e +80 mil seguidores em 1 mês.">
<meta property="og:image" content="img/capa.jpg">
<meta name="theme-color" content="#07080C">
<link rel="icon" href="img/perfil.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Playfair+Display:ital,wght@1,600;1,700&family=Inter:wght@400;500;600;700&family=Special+Elite&display=swap">
<style>
:root{{--noite:#07080C;--noite2:#0C0E15;--sangue:#E5383B;--brasa:#FF5A4E;--lua:#EDE7DA;--ambar:#F2B84B;--nevoa:#9A97A6;--linha:#1E1D26}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;overflow-x:clip}}
body{{margin:0;background:var(--noite);color:var(--lua);font-family:Inter,system-ui,sans-serif;font-size:17px;line-height:1.6;-webkit-font-smoothing:antialiased;overflow-x:hidden}}
a{{color:inherit}}
img{{display:block;max-width:100%}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 24px}}
.anton{{font-family:Anton,Impact,sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:.01em;line-height:.92}}
.serif{{font-family:'Playfair Display',Georgia,serif;font-style:italic;font-weight:600}}
.tipo{{font-family:'Special Elite',monospace}}
.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}}

/* grão de filme por cima de tudo */
.grao{{position:fixed;inset:0;z-index:90;pointer-events:none;opacity:.07;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");animation:grao .6s steps(4) infinite}}
@keyframes grao{{0%{{background-position:0 0}}25%{{background-position:-37px 23px}}50%{{background-position:41px -19px}}75%{{background-position:-23px -43px}}100%{{background-position:0 0}}}}

/* faixa de oferta */
.faixa{{display:block;background:var(--sangue);color:#120607;text-decoration:none;text-align:center;font-weight:700;font-size:14px;letter-spacing:.04em;padding:9px 16px;position:relative;z-index:20}}
.faixa s{{opacity:.65}}

/* topo */
header{{position:absolute;left:0;right:0;top:38px;z-index:15}}
header .wrap{{display:flex;align-items:center;justify-content:space-between;gap:16px;padding-top:18px;padding-bottom:18px}}
.marca{{display:flex;align-items:center;gap:12px;text-decoration:none}}
.marca img{{width:42px;height:42px;border-radius:50%;border:1px solid #3a2a30}}
.marca b{{font-family:Anton,Impact,sans-serif;font-weight:400;font-size:20px;letter-spacing:.05em;text-transform:uppercase}}
nav{{display:flex;align-items:center;gap:26px;font-size:15px}}
nav a{{text-decoration:none;color:#C9C4D6}}
nav a:hover{{color:var(--lua)}}
.btn{{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:12px 24px;border-radius:4px;background:var(--sangue);color:#120607;font-weight:700;text-decoration:none;transition:transform .15s,background .15s,box-shadow .15s;box-shadow:0 0 0 rgba(229,56,59,0)}}
.btn svg{{width:18px;height:18px}}
.btn:hover{{background:var(--brasa);transform:translateY(-2px);box-shadow:0 10px 40px rgba(229,56,59,.35)}}
.btn.fantasma{{background:transparent;color:var(--lua);border:1px solid #3E3848}}
.btn.fantasma:hover{{border-color:var(--lua);box-shadow:none}}
.redes{{display:flex;gap:8px}}
.redes a{{width:44px;height:44px;border-radius:50%;border:1px solid #34303f;display:inline-flex;align-items:center;justify-content:center;color:#C9C4D6;transition:color .15s,border-color .15s}}
.redes a:hover{{color:var(--lua);border-color:var(--lua)}}
.redes svg{{width:20px;height:20px}}

/* HERO com lanterna */
.hero{{position:relative;min-height:max(760px,100svh);overflow:hidden;background:linear-gradient(180deg,#05060A 0%,#0A0C14 55%,#1E0D11 82%,#07080C 100%);cursor:crosshair}}
.ceu{{position:absolute;inset:0}}
.lua{{position:absolute;z-index:3;right:9%;top:16%;width:86px;height:86px;border-radius:50%;background:radial-gradient(circle at 40% 38%,#FBF7EE,#D8D0C0 70%);box-shadow:0 0 60px 18px rgba(237,231,218,.18),0 0 180px 60px rgba(237,231,218,.07)}}
.horizonte{{position:absolute;left:0;right:0;bottom:0;height:46%;background:radial-gradient(ellipse at 50% 100%,rgba(229,56,59,.28),rgba(229,56,59,0) 62%)}}
.criaturas{{position:absolute;left:0;right:0;bottom:0;height:58%;display:flex;justify-content:center;align-items:flex-end;gap:0;filter:saturate(.9)}}
.criaturas img{{height:100%;width:auto;aspect-ratio:1/1;object-fit:cover;flex:0 0 auto;-webkit-mask-image:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent),linear-gradient(0deg,transparent,#000 18%);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent,#000 22%,#000 78%,transparent),linear-gradient(0deg,transparent,#000 18%);mask-composite:intersect;margin:0 -7%}}
.escuro{{position:absolute;inset:0;background:radial-gradient(circle 210px at var(--x,60%) var(--y,70%),rgba(4,4,7,0) 0%,rgba(4,4,7,.35) 45%,rgba(4,4,7,.96) 100%);pointer-events:none}}
.olhos{{position:absolute;display:flex;gap:14px;pointer-events:none;animation:piscar 6s infinite}}
.olhos i{{width:9px;height:6px;border-radius:50%;background:#F2C14E;box-shadow:0 0 10px 3px rgba(242,193,78,.6)}}
@keyframes piscar{{0%,46%,50%,100%{{transform:scaleY(1);opacity:1}}48%{{transform:scaleY(.1)}}70%,78%{{opacity:0}}}}
.hero .wrap{{position:relative;z-index:5;padding-top:170px;padding-bottom:80px;pointer-events:none}}
.hero .wrap a,.hero .wrap .aviso{{pointer-events:auto}}
.kicker{{font-family:'Special Elite',monospace;color:var(--sangue);letter-spacing:.14em;font-size:15px;margin:0 0 18px}}
.kicker .relogio{{animation:relogio 1s steps(1) infinite}}
@keyframes relogio{{50%{{opacity:.3}}}}
h1{{margin:0;font-size:clamp(96px,13.5vw,196px);text-shadow:0 0 40px rgba(0,0,0,.6)}}
h1 .linha2{{display:block;color:var(--sangue);font-size:.62em;letter-spacing:.14em;margin-top:.06em}}
.pisca{{animation:lampada 7s infinite}}
@keyframes lampada{{0%,88%,92%,96%,100%{{opacity:1}}89%,93%{{opacity:.25}}90.5%{{opacity:.8}}}}
.sub{{margin:18px 0 0;font-size:clamp(26px,3.2vw,40px);color:var(--lua)}}
.lead{{max-width:560px;margin:18px 0 0;color:#C9C4D6;font-size:18px}}
.acoes{{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}}
.aviso{{display:flex;gap:12px;align-items:flex-start;max-width:560px;margin-top:28px;padding:14px 16px;border:1px dashed var(--ambar);background:rgba(7,8,12,.75);color:#E9E2D2;font-size:15px;line-height:1.5}}
.aviso svg{{flex:0 0 22px;width:22px;height:22px;color:var(--ambar);margin-top:1px}}
.aviso b{{color:var(--ambar)}}
.dica{{position:absolute;z-index:6;left:50%;bottom:26px;transform:translateX(-50%);font-family:'Special Elite',monospace;font-size:13px;letter-spacing:.12em;color:#6F6B7C;pointer-events:none}}

/* blocos */
section{{position:relative}}
.secao{{padding:110px 0}}
.rotulo{{font-family:'Special Elite',monospace;color:var(--sangue);letter-spacing:.14em;font-size:14px;margin:0 0 14px}}
h2{{margin:0;font-size:clamp(48px,7vw,96px)}}
h2 em{{font-family:'Playfair Display',Georgia,serif;font-style:italic;font-weight:600;text-transform:none;letter-spacing:0;color:var(--sangue)}}
.revela{{opacity:0;transform:translateY(40px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1)}}
.revela.visto{{opacity:1;transform:none}}

/* vídeo */
.video{{background:linear-gradient(180deg,var(--noite) 0%,#0B0C13 100%)}}
.video .wrap{{max-width:1040px;text-align:center}}
.tela{{position:relative;margin:40px auto 0}}
.tela::before{{content:"";position:absolute;inset:-14% -10%;background:radial-gradient(ellipse at 50% 60%,rgba(229,56,59,.22),rgba(229,56,59,0) 65%);z-index:0;pointer-events:none}}
.tela video{{position:relative;z-index:1;width:100%;aspect-ratio:16/9;background:#000;border:1px solid #26232f;display:block}}
.estilos{{display:flex;justify-content:center;align-items:stretch;margin-top:48px;text-align:left}}
.estilos div{{flex:1 1 0;padding:0 28px}}
.estilos div+div{{border-left:1px solid var(--linha)}}
.estilos b{{display:block;font-family:'Playfair Display',Georgia,serif;font-style:italic;font-weight:700;font-size:52px;line-height:1}}
.estilos div:nth-child(2) b{{color:var(--ambar)}}
.estilos span{{display:block;margin-top:10px;color:var(--nevoa);font-size:15px}}
.mesmo{{margin:34px 0 0;color:var(--ambar);font-weight:700;letter-spacing:.16em;font-size:13px;text-transform:uppercase}}

/* números */
.numeros .wrap{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid var(--linha);border-bottom:1px solid var(--linha)}}
.num{{padding:46px 20px;text-align:center}}
.num+.num{{border-left:1px solid var(--linha)}}
.num b{{display:block;font-size:clamp(64px,8.5vw,120px);white-space:nowrap}}
.num span{{display:block;margin-top:10px;color:var(--nevoa);font-size:16px}}
.num.vermelho b{{color:var(--sangue)}}
.prova{{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:12px 24px;padding:28px 24px 0;color:var(--nevoa);font-size:14px;text-align:center}}

/* rolo de filme */
.filme{{margin-top:90px;background:#030304;padding:22px 0;overflow:hidden;position:relative}}
.filme::before,.filme::after{{content:"";position:absolute;left:0;right:0;height:12px;background:repeating-linear-gradient(90deg,transparent 0 14px,#1d1b22 14px 30px);z-index:2}}
.filme::before{{top:5px}}.filme::after{{bottom:5px}}
.rolo{{display:flex;gap:10px;width:max-content;animation:rolar 70s linear infinite}}
.rolo img{{width:190px;height:190px;object-fit:cover;filter:grayscale(1) contrast(1.15) brightness(.8);transition:filter .3s}}
.rolo img:hover{{filter:none}}
@keyframes rolar{{to{{transform:translateX(-50%)}}}}

/* kit */
.kit .topo{{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:24px}}
.kit .topo p{{max-width:420px;margin:0;color:#C9C4D6}}
.abas{{display:flex;flex-wrap:wrap;gap:6px 28px;margin-top:46px;border-bottom:1px solid var(--linha)}}
.aba{{background:none;border:none;color:var(--nevoa);font:inherit;font-weight:600;font-size:16px;padding:12px 0;min-height:44px;cursor:pointer;border-bottom:2px solid transparent;margin-bottom:-1px}}
.aba:hover{{color:var(--lua)}}
.aba.on{{color:var(--lua);border-bottom-color:var(--sangue)}}
.desc{{margin:18px 0 0;color:var(--nevoa);font-size:15px}}
.galeria{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(240px,42vw),1fr));gap:12px;margin-top:26px}}
.galeria figure{{margin:0;position:relative;overflow:hidden;background:#0d0d12}}
.galeria figure[hidden],.desc[hidden]{{display:none}}
.galeria img{{width:100%;aspect-ratio:var(--r);object-fit:cover;filter:grayscale(.85) brightness(.7);transform:scale(1.02);transition:filter .45s,transform .6s}}
.galeria figure:hover img,.galeria figure.aceso img{{filter:none;transform:scale(1.07)}}
.galeria figcaption{{position:absolute;left:0;right:0;bottom:0;padding:26px 12px 10px;font-family:'Special Elite',monospace;font-size:14px;color:var(--lua);background:linear-gradient(0deg,rgba(0,0,0,.85),transparent)}}

/* oferta */
.oferta{{background:radial-gradient(ellipse at 50% 100%,rgba(229,56,59,.25),rgba(229,56,59,0) 60%),var(--noite);text-align:center;overflow:hidden}}
.oferta h2{{font-size:clamp(70px,12vw,170px)}}
.oferta h2 span{{color:var(--sangue)}}
.cartaz{{max-width:640px;margin:46px auto 0;text-align:left}}
.cartaz ul{{list-style:none;margin:0;padding:0;border-top:1px solid var(--linha)}}
.cartaz li{{padding:14px 0;border-bottom:1px solid var(--linha);display:flex;gap:14px;color:#D9D3E3}}
.cartaz li::before{{content:"+";font-family:Anton,Impact,sans-serif;font-size:20px;line-height:1.3;color:var(--sangue);flex:0 0 auto}}
.cartaz li.nao{{color:var(--nevoa)}}
.cartaz li.nao::before{{content:"—";color:var(--nevoa)}}
.preco{{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:20px;margin-top:34px}}
.preco .de{{color:var(--nevoa);font-size:18px}}
.preco .de s{{text-decoration-color:var(--sangue);text-decoration-thickness:3px}}
.preco .selo{{display:inline-block;margin-left:10px;background:var(--sangue);color:#120607;font-weight:800;font-size:12px;letter-spacing:.08em;padding:3px 8px;vertical-align:3px}}
.preco .valor{{display:block;font-size:clamp(64px,10vw,104px);line-height:1;margin-top:6px}}
.preco .btn{{min-height:58px;font-size:18px;padding:16px 30px}}
.garantia{{margin:22px 0 0;color:var(--nevoa);font-size:14px}}

/* dúvidas */
.duvidas .wrap{{max-width:860px}}
details{{border-bottom:1px solid var(--linha)}}
details:first-of-type{{border-top:1px solid var(--linha)}}
summary{{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;padding:22px 0;font-weight:600;font-size:19px}}
summary::-webkit-details-marker{{display:none}}
summary span::before{{content:"+";font-family:Anton,Impact,sans-serif;color:var(--sangue);font-size:26px;line-height:1}}
details[open] summary span::before{{content:"–"}}
details p{{margin:0;padding:0 0 22px;color:var(--nevoa);max-width:720px}}

footer{{border-top:1px solid var(--linha);padding:30px 0;color:var(--nevoa);font-size:14px}}
footer .wrap{{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between}}

@media (max-width:760px){{
  nav .so-pc{{display:none}}
  header{{top:56px}}
  .hero .wrap{{padding-top:150px}}
  .lua{{width:56px;height:56px;right:7%;top:13%}}
  .criaturas{{height:40%}}
  .estilos{{flex-direction:column;gap:22px}}
  .estilos div{{padding:0}}
  .estilos div+div{{border-left:none;border-top:1px solid var(--linha);padding-top:22px}}
  .numeros .wrap{{grid-template-columns:1fr}}
  .num+.num{{border-left:none;border-top:1px solid var(--linha)}}
  .num{{padding:30px 10px}}
  .secao{{padding:80px 0}}
  .dica{{display:none}}
  .preco .btn{{width:100%;justify-content:center}}
}}
@media (prefers-reduced-motion:reduce){{*{{animation:none !important;transition:none !important}}.revela{{opacity:1;transform:none}}}}
</style>
</head>
<body>
<div class="grao" aria-hidden="true"></div>

<a class="faixa" href="{HOT}" target="_blank" rel="noopener">OFERTA DE LANÇAMENTO: de <s>R$ 100</s> por {PRECO} · 42% OFF →</a>

<header>
  <div class="wrap">
    <a class="marca" href="#topo"><img src="img/perfil.jpg" alt=""><b>Escolha do Medo</b></a>
    <nav aria-label="Seções">
      <a class="so-pc" href="#video">Vídeo</a>
      <a class="so-pc" href="#kit">O kit</a>
      <a class="so-pc" href="#duvidas">Dúvidas</a>
      <a class="btn" href="{HOT}" target="_blank" rel="noopener">Comprar</a>
    </nav>
  </div>
</header>

<main id="topo">
<section class="hero" id="hero">
  <div class="ceu" aria-hidden="true"><canvas id="estrelas"></canvas></div>
  <div class="lua" aria-hidden="true"></div>
  <div class="horizonte" aria-hidden="true"></div>
  <div class="criaturas" aria-hidden="true">{hero_imgs}</div>
  <div class="escuro" id="escuro" aria-hidden="true"></div>
  <div class="olhos" aria-hidden="true" style="left:6%;bottom:9%"><i></i><i></i></div>
  <div class="olhos" aria-hidden="true" style="right:18%;top:66%;animation-delay:2.4s;gap:10px"><i></i><i></i></div>
  <div class="wrap">
    <p class="kicker">O CURSO · <span class="relogio">03:00</span></p>
    <h1 class="anton"><span class="pisca">Terror</span><span class="linha2">com IA</span></h1>
    <p class="sub serif">do zero ao primeiro vídeo</p>
    <p class="lead">Você escreve a ideia e a IA monta a animação com você: roteiro, cenário, personagem, voz e som. Sem desenhar, sem programar e sem aparecer.</p>
    <div class="acoes">
      <a class="btn" href="{HOT}" target="_blank" rel="noopener">Quero entrar por {PRECO} {ICO["seta"]}</a>
      <a class="btn fantasma" href="#video">Assistir o vídeo</a>
    </div>
    <div class="aviso" role="note">{ICO["alerta"]}<span><b>Precisa de assinatura paga do Claude (IA).</b> Ela não está inclusa e é paga à parte, direto pra Anthropic. Sem ela, o estúdio não funciona.</span></div>
  </div>
  <p class="dica" aria-hidden="true">[ mexa a lanterna ]</p>
</section>

<section class="video secao" id="video">
  <div class="wrap">
    <p class="rotulo revela">ASSISTA ANTES DE COMPRAR</p>
    <h2 class="anton revela">Feito por <em>uma pessoa só</em></h2>
    <div class="tela revela"><video src="video/video-venda.mp4" poster="video/video-capa.jpg" controls playsinline preload="metadata"></video></div>
    <div class="estilos revela">
      <div><b>2D</b><span>Desenho chapado, simples e direto.</span></div>
      <div><b>2.5D</b><span>Camadas com profundidade e câmera passeando. Cara de filme.</span></div>
      <div><b>3D</b><span>Cenário inteiro em volta, a história pelos olhos do personagem.</span></div>
    </div>
    <p class="mesmo revela">O mesmo estúdio faz os três · no computador ou pela nuvem, até no celular</p>
  </div>
</section>

<section class="numeros" aria-label="Resultados do perfil">
  <div class="wrap revela">
    <div class="num"><b class="anton" data-conta="20" data-pre="+" data-pos=" mi">+20 mi</b><span>de visualizações</span></div>
    <div class="num"><b class="anton" data-conta="80" data-pre="+" data-pos=" mil">+80 mil</b><span>seguidores</span></div>
    <div class="num vermelho"><b class="anton">1 mês</b><span>foi o tempo que levou</span></div>
  </div>
  <div class="prova">{redes()}<span>Resultado real do @escolhadomedo. Não é mágica e não prometo resultado: é o método que eu uso toda semana.</span></div>
  <div class="filme" aria-hidden="true"><div class="rolo">{filme}</div></div>
</section>

<section class="kit secao" id="kit">
  <div class="wrap">
    <div class="topo">
      <div>
        <p class="rotulo revela">O QUE VOCÊ LEVA</p>
        <h2 class="anton revela">+500 peças <em>prontas</em></h2>
      </div>
      <p class="revela">O kit que eu uso nos meus vídeos: lendas, criaturas, cenários, personagens e objetos, todos originais e no mesmo estilo. A IA monta as cenas com eles.</p>
    </div>
    <div class="abas" role="tablist" aria-label="Categorias do kit">{abas}</div>
    {descs}
    <div class="galeria">{gal}</div>
  </div>
</section>

<section class="oferta secao" id="comprar">
  <div class="wrap">
    <p class="rotulo revela">TERROR COM IA</p>
    <h2 class="anton revela">Começa <span>agora</span></h2>
    <div class="cartaz revela">
      <ul>
        <li>O estúdio montado passo a passo, com o kit de +500 peças</li>
        <li>Roteiro que prende nos primeiros segundos</li>
        <li>O vídeo inteiro: cenário, personagem, voz e som, em 2D, 2.5D ou 3D</li>
        <li>Como postar em cada rede, ler os números e gastar menos por vídeo</li>
        <li class="nao">Não inclui a assinatura do Claude (paga à parte)</li>
      </ul>
      <div class="aviso" role="note" style="max-width:none">{ICO["alerta"]}<span><b>Importante: precisa de assinatura paga do Claude (IA).</b> Ela não está inclusa no produto e é paga à parte, direto pra Anthropic.</span></div>
      <div class="preco">
        <div><span class="de">de <s>R$ 100</s> por</span><span class="selo">42% OFF</span><b class="valor anton">{PRECO}</b></div>
        <a class="btn" href="{HOT}" target="_blank" rel="noopener">Quero entrar {ICO["seta"]}</a>
      </div>
      <p class="garantia">Pagamento seguro pela Hotmart · 7 dias de garantia: não curtiu, devolvemos o valor.</p>
    </div>
  </div>
</section>

<section class="duvidas secao" id="duvidas">
  <div class="wrap">
    <h2 class="anton revela" style="margin-bottom:34px">Dúvidas</h2>
    {faq}
  </div>
</section>
</main>

<footer>
  <div class="wrap">
    <span>Escolha do Medo · @escolhadomedo</span>
    {redes()}
    <span>Pagamento seguro pela Hotmart</span>
  </div>
</footer>

<script>
(function(){{
  var reduz = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // estrelas
  var c = document.getElementById('estrelas'), hero = document.getElementById('hero');
  var ctx = c.getContext('2d'), est = [];
  function tam(){{ c.width = hero.clientWidth; c.height = hero.clientHeight; c.style.width='100%'; c.style.height='100%';
    est = []; var n = Math.round(c.width * c.height / 9000);
    for (var i=0;i<n;i++) est.push({{x:Math.random()*c.width, y:Math.random()*c.height*0.7, r:Math.random()*1.2+0.2, f:Math.random()*6}}); }}
  tam(); window.addEventListener('resize', tam);
  function ceu(t){{ ctx.clearRect(0,0,c.width,c.height);
    for (var i=0;i<est.length;i++){{ var s=est[i]; var a = reduz ? .6 : .35 + .65*Math.abs(Math.sin(t/1400 + s.f));
      ctx.globalAlpha=a; ctx.fillStyle='#EDE7DA'; ctx.beginPath(); ctx.arc(s.x,s.y,s.r,0,6.283); ctx.fill(); }}
    if(!reduz) requestAnimationFrame(ceu); }}
  requestAnimationFrame(ceu);

  // lanterna: segue o mouse; sem mouse, passeia sozinha
  var esc = document.getElementById('escuro'), mexeu = false, alvo = {{x:.6,y:.72}}, atual = {{x:.6,y:.72}};
  hero.addEventListener('pointermove', function(e){{ var r = hero.getBoundingClientRect();
    if (e.pointerType === 'mouse') {{ mexeu = true; alvo.x = (e.clientX - r.left)/r.width; alvo.y = (e.clientY - r.top)/r.height; }} }});
  hero.addEventListener('pointerleave', function(){{ mexeu = false; }});
  function lanterna(t){{
    if (!mexeu) {{ alvo.x = .5 + .38*Math.sin(t/2300); alvo.y = .74 + .1*Math.sin(t/1700); }}
    atual.x += (alvo.x - atual.x)*.12; atual.y += (alvo.y - atual.y)*.12;
    var tremor = reduz ? 0 : (Math.random()-.5)*.004;
    esc.style.setProperty('--x', ((atual.x+tremor)*100)+'%'); esc.style.setProperty('--y', ((atual.y+tremor)*100)+'%');
    if(!reduz) requestAnimationFrame(lanterna); }}
  requestAnimationFrame(lanterna);

  // aparecer ao rolar + contadores
  var io = new IntersectionObserver(function(es){{ es.forEach(function(e){{ if(!e.isIntersecting) return; e.target.classList.add('visto');
    e.target.querySelectorAll('[data-conta]').forEach(conta); io.unobserve(e.target); }}); }}, {{threshold:.2}});
  document.querySelectorAll('.revela').forEach(function(el){{ io.observe(el); }});
  function conta(el){{ if (reduz) return; var fim=+el.dataset.conta, ini=performance.now();
    (function passo(t){{ var p=Math.min(1,(t-ini)/1400), v=Math.round(fim*(1-Math.pow(1-p,3)));
      el.textContent = el.dataset.pre + v + el.dataset.pos; if(p<1) requestAnimationFrame(passo); }})(ini); }}

  // abas do kit
  document.querySelectorAll('.aba').forEach(function(b){{ b.addEventListener('click', function(){{ var k=b.dataset.aba;
    document.querySelectorAll('.aba').forEach(function(x){{ var on=x===b; x.classList.toggle('on',on); x.setAttribute('aria-selected',on); }});
    document.querySelectorAll('[data-grupo]').forEach(function(f){{ f.hidden=f.dataset.grupo!==k; }});
    document.querySelectorAll('[data-desc]').forEach(function(d){{ d.hidden=d.dataset.desc!==k; }}); }}); }});

  // no celular, as peças acendem quando passam pelo meio da tela
  if (!window.matchMedia('(hover: hover)').matches) {{
    var io2 = new IntersectionObserver(function(es){{ es.forEach(function(e){{ e.target.classList.toggle('aceso', e.isIntersecting); }}); }}, {{rootMargin:'-35% 0px -35% 0px'}});
    document.querySelectorAll('.galeria figure').forEach(function(f){{ io2.observe(f); }});
  }}
}})();
</script>
</body>
</html>
'''
open('/home/claude/web/index.html', 'w', encoding='utf-8').write(page)
print(len(page))
