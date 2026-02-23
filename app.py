import streamlit as st
import os

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(
    page_title="RMA | Estratégia Jurídica Digital",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- CSS PREMIUM (AZUL INSTITUCIONAL & CONTRASTE) ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700&family=Montserrat:wght@300;400;600&display=swap');

    .stApp {
        background-color: #0A1E35;
    }

    h1, h2, h3, .title-font {
        font-family: 'Cinzel', serif;
        color: #c3ab77;
        text-align: center;
        text-transform: uppercase;
        letter-spacing: 3px;
        font-weight: 700;
    }

    .body-font, p, li, div {
        font-family: 'Montserrat', sans-serif;
        color: #FFFFFF;
        line-height: 1.8;
        font-size: 18px;
    }

    .slide-card {
        background: rgba(255, 255, 255, 0.03);
        padding: 45px;
        border-radius: 20px;
        border: 1px solid rgba(195, 171, 119, 0.3);
        margin-bottom: 60px;
        box-shadow: 0 15px 35px rgba(0,0,0,0.5);
    }

    .gold-line {
        height: 2px;
        background: linear-gradient(90deg, transparent, #c3ab77, transparent);
        margin: 25px 0;
    }

    .highlight-red {
        color: #ff4b4b;
        font-weight: 700;
        text-transform: uppercase;
    }

    .highlight-gold {
        color: #c3ab77;
        font-weight: 600;
    }

    ul {
        list-style-type: none;
        padding-left: 0;
    }
    li::before {
        content: "• ";
        color: #c3ab77;
        margin-right: 10px;
    }
</style>
""", unsafe_allow_html=True)

# --- SLIDE 1: CAPA (LOGO AMPLIADA) ---
st.markdown('<div style="text-align: center; padding-top: 30px;">', unsafe_allow_html=True)
if os.path.exists("logo3d.png"):
    st.image("logo3d.png", width=450) # Logo significativamente maior
st.markdown('<h1 style="font-size: 50px; margin-top: 20px;">RODRIGO DE MELO ALEXANDRE</h1>', unsafe_allow_html=True)
st.markdown('<p class="body-font" style="letter-spacing: 6px; opacity: 0.8; font-size: 20px;">ADVOCACIA E CONSULTORIA JURÍDICA | OAB/MG 194.342</p>', unsafe_allow_html=True)
st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)
st.markdown('<h2 class="title-font" style="font-size: 30px;">Ação de Responsabilidade Civil</h2>', unsafe_allow_html=True)
st.markdown('<p class="body-font" style="font-size: 24px;">Cliente: <b class="highlight-gold">Gabriel Cardoso Camargos</b></p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)
st.markdown("<br><br><br>", unsafe_allow_html=True)

# --- SLIDE 2: RESUMO DETALHADO (TEXTO AMPLIADO) ---
st.markdown('<div class="slide-card">', unsafe_allow_html=True)
col1, col2 = st.columns([1.5, 1])
with col1:
    st.markdown('<h2 style="text-align:left;">02. Resumo Executivo do Caso</h2>', unsafe_allow_html=True)
    st.markdown("""
    <div class="body-font">
    O cenário jurídico atual não se limita mais ao processo nº 5262841-13.2024.8.13.0024. 
    Estamos diante de uma <b class="highlight-gold">nova lide autônoma</b> causada por comportamentos ilícitos 
    posteriores ao trânsito em julgado.<br><br>
    O ofensor, PAULO CESAR SANTOS ABREU, iniciou uma campanha deliberada de difamação que inclui:
    <ul>
        <li><b>Assédio Digital:</b> Publicações públicas expondo dados financeiros do cliente.</li>
        <li><b>Interferência Profissional:</b> Contatos diretos com o empregador visando prejudicar a subsistência do Gabriel.</li>
        <li><b>Exposição Social:</b> Envio de mensagens a terceiros estranhos à relação processual original.</li>
    </ul>
    Tais fatos violam a dignidade humana e configuram abuso de direito explícito.
    </div>
    """, unsafe_allow_html=True)
with col2:
    if os.path.exists("foto_perfil.jpg"):
        st.image("foto_perfil.jpg", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- SLIDE 3: ESCOPO ---
st.markdown('<div class="slide-card">', unsafe_allow_html=True)
st.markdown('<h2>03. Escopo do Trabalho Jurídico</h2>', unsafe_allow_html=True)
st.markdown("""
<div class="body-font" style="text-align: center;">
Atuação focada na repressão imediata de atos de exposição indevida e cobrança vexatória.
</div>
<div class="body-font" style="column-count: 2; margin-top: 30px;">
    <ul>
        <li>Blindagem de imagem via tutela de urgência.</li>
        <li>Consultoria para colheita técnica de provas digitais.</li>
        <li>Representação em audiências e instâncias recursais.</li>
        <li>Intermediação em cartórios para lavratura de Atas Notariais.</li>
    </ul>
</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- SLIDE 4: FUNDAMENTAÇÃO ---
st.markdown('<div class="slide-card">', unsafe_allow_html=True)
st.markdown('<h2>04. Fundamentação Técnica</h2>', unsafe_allow_html=True)
st.markdown("""
<div class="body-font">
    <p><b class="highlight-gold">Art. 187, Código Civil:</b> O abuso de direito ocorre quando o credor excede manifestamente os limites impostos pela boa-fé ao exercer sua prerrogativa.</p>
    <p><b class="highlight-gold">Art. 5º, X, Constituição Federal:</b> São invioláveis a intimidade, a vida privada, a honra e a imagem das pessoas.</p>
    <p><b class="highlight-gold">Súmula 403, STJ:</b> Independe de prova do prejuízo a indenização pela publicação não autorizada da imagem.</p>
</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- SLIDE 5: IMPACTO ---
st.markdown('<div class="slide-card">', unsafe_allow_html=True)
st.markdown('<h2>05. O que isso significa para você?</h2>', unsafe_allow_html=True)
st.markdown("""
<div class="body-font" style="text-align: center;">
Significa que <b class="highlight-gold">vencer um processo não dá ao Paulo o direito de destruir sua reputação</b>. 
Estamos mudando a posição do tabuleiro: você deixa de ser o devedor passivo e passa a ser o autor que exige respeito à lei. 
A justiça penaliza quem tenta fazer "justiça com as próprias mãos" através da humilhação pública.
</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- SLIDE 6: OBJETIVOS ---
st.markdown('<div class="slide-card">', unsafe_allow_html=True)
st.markdown('<h2>06. Nossos Objetivos Estratégicos</h2>', unsafe_allow_html=True)
c1, c2 = st.columns(2)
with c1:
    st.markdown('<h4 class="title-font" style="font-size:16px;">Liminar (Urgente)</h4>', unsafe_allow_html=True)
    st.markdown('<div class="body-font">Suspensão de perfis e remoção de posts em 24h. Aplicação de <b>multa diária</b> pesada em caso de descumprimento.</div>', unsafe_allow_html=True)
with c2:
    st.markdown('<h4 class="title-font" style="font-size:16px;">Mérito (Final)</h4>', unsafe_allow_html=True)
    st.markdown('<div class="body-font">Condenação ao pagamento de <b>indenização por danos morais</b> e proibição definitiva de novas ofensas.</div>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- SLIDE 7: OBRIGAÇÃO DO CLIENTE (TEXTO ENDURECIDO) ---
st.markdown('<div class="slide-card" style="border-left: 10px solid #ff4b4b;">', unsafe_allow_html=True)
col_f, col_t = st.columns([1, 2])
with col_f:
    if os.path.exists("foto_discreta.jpg"):
        st.image("foto_discreta.jpg", use_container_width=True)
with col_t:
    st.markdown('<h2 style="text-align:left; color:#ff4b4b;">07. Sua Responsabilidade Indispensável</h2>', unsafe_allow_html=True)
    st.markdown("""
    <div class="body-font">
    Conforme previsto na <b>Cláusula 3.3</b> do nosso contrato, o sucesso deste caso não depende apenas do advogado. 
    Você deve <b class="highlight-red">ir atrás das provas ativamente</b>.<br><br>
    <b>O que você precisa entregar:</b>
    <ul>
        <li>Identificação real de testemunhas que visualizaram os posts (Prints não bastam, precisamos de nomes).</li>
        <li>Relatos de pessoas que receberam ligações ou mensagens diretas.</li>
        <li>Contatos de pessoas no seu ambiente de trabalho que presenciaram a conduta do ofensor.</li>
    </ul>
    <p class="highlight-red">Sem essas provas, as chances de êxito da liminar são drasticamente reduzidas.</p>
    </div>
    """, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- SLIDE 8: IMPORTÂNCIA DAS PROVAS ---
st.markdown('<div class="slide-card">', unsafe_allow_html=True)
st.markdown('<h2>08. O Peso das Provas Anteriores</h2>', unsafe_allow_html=True)
st.markdown("""
<div class="body-font">
A Liminar é uma exceção. Para o juiz concedê-la antes de ouvir o outro lado, ele precisa ter <b class="highlight-gold">certeza visual do dano</b>. 
As provas que você colher alimentarão o pedido de suspensão das redes sociais. 
Quanto mais robusto for o seu material, mais alta será a multa que estabeleceremos para forçar o silêncio dele.
</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- SLIDE 9: CHECKLIST ---
st.markdown('<div class="slide-card">', unsafe_allow_html=True)
st.markdown('<h2>09. Checklist de Ação Imediata</h2>', unsafe_allow_html=True)
st.markdown("""
<div class="body-font">
    - [ ] Identificar 03 testemunhas-chave.<br>
    - [ ] Coletar números de telefone e nomes completos.<br>
    - [ ] Organizar o cronograma para ida ao Cartório (Ata Notarial).<br>
    - [ ] Realizar o pagamento da 1ª parcela de honorários para início do protocolo.
</div>
""", unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- SLIDE 10: HONORÁRIOS E FECHAMENTO ---
st.markdown('<div class="slide-card">', unsafe_allow_html=True)
c_txt, c_img = st.columns([2, 1])
with c_txt:
    st.markdown('<h2>10. Investimento e Início</h2>', unsafe_allow_html=True)
    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="body-font">
    <b>Valor Total:</b> R$ 2.000,00<br>
    <b>Forma de Pagamento:</b> 04 parcelas de R$ 500,00.<br>
    <b>Vencimento 1ª Parcela:</b> 23/02/2026 (Hoje).<br><br>
    <p class="highlight-gold">A atuação técnica e a custódia das provas digitais iniciam-se imediatamente após a assinatura e o primeiro aporte.</p>
    </div>
    """, unsafe_allow_html=True)
with c_img:
    if os.path.exists("foto_sentado.jpg"):
        st.image("foto_sentado.jpg", use_container_width=True)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<p style="text-align:center; font-family:Cinzel; color:#c3ab77; opacity:0.5;">RMA | Tecnologia e Direito Digital</p>', unsafe_allow_html=True)