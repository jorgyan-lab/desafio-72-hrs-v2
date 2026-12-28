"""Gera a apresentação executiva .pptx (10 slides · 10 min) pronta para o Google Slides.

Usa a paleta oficial do Simulador Banestes, o logo já autorizado em
``app/static/img/logo-app.png`` (zero dados pessoais) e estatísticas reais
lidas dos 5 CSVs em ``docs/entregaveis-sheets/``. Todas as falas sugeridas
vão nas *Notas do apresentador* (Speaker Notes) para manter os slides limpos.

Uso:
    python tools/build_pitch_pptx.py
"""

from __future__ import annotations

import csv
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent.parent
LOGO_PATH = ROOT / 'app' / 'static' / 'img' / 'logo-app.png'
SHEETS_DIR = ROOT / 'docs' / 'entregaveis-sheets'
OUT_PPTX = ROOT / 'docs' / 'pitch-banestes-bcb-601-602-603-10min.pptx'

# Paleta executiva Banestes (alinhada ao Simulador)
BLUE = RGBColor(0x00, 0x52, 0xE0)
BLUE_DARK = RGBColor(0x0A, 0x1B, 0x45)
BLUE_SOFT = RGBColor(0xEE, 0xF4, 0xFF)
BG_LIGHT = RGBColor(0xF6, 0xF8, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREEN = RGBColor(0x00, 0x99, 0x66)
GREEN_SOFT = RGBColor(0xE8, 0xF9, 0xF1)
AMBER = RGBColor(0xC5, 0x7D, 0x00)
AMBER_SOFT = RGBColor(0xFF, 0xF6, 0xE0)
RED = RGBColor(0xC7, 0x38, 0x2B)
RED_SOFT = RGBColor(0xFF, 0xEE, 0xEC)
INK = RGBColor(0x13, 0x20, 0x3D)
MUTED = RGBColor(0x4F, 0x5E, 0x7B)
BORDER = RGBColor(0xD2, 0xDF, 0xF6)

FONT = 'Calibri'


def _count_csv_rows(name: str) -> int:
    path = SHEETS_DIR / name
    if not path.exists():
        return 0
    with path.open('r', encoding='utf-8-sig', newline='') as fh:
        return sum(1 for _ in csv.DictReader(fh))


def _set_bg(slide, color: RGBColor):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def _add_rect(slide, left, top, width, height, *, fill_color: RGBColor, line_color: RGBColor | None = None, rounded: bool = True):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shape = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    if rounded:
        try:
            shape.adjustments[0] = 0.06
        except Exception:
            pass
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color is not None:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(1.2)
    else:
        shape.line.fill.background()
    return shape


def _add_textbox(slide, left, top, width, height, text: str, *, size: int = 16, bold: bool = False, color: RGBColor = INK, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return tb


def _add_bullets(slide, left, top, width, height, items: list[tuple[str, str]], *, size: int = 13.5, space_after: int = 8):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    for idx, (lead, body) in enumerate(items):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.18
        r1 = p.add_run()
        r1.text = f'• {lead}: ' if body else f'• {lead}'
        r1.font.name = FONT
        r1.font.size = Pt(size)
        r1.font.bold = True
        r1.font.color.rgb = BLUE_DARK
        if body:
            r2 = p.add_run()
            r2.text = body
            r2.font.name = FONT
            r2.font.size = Pt(size)
            r2.font.bold = False
            r2.font.color.rgb = INK
    return tb


def _add_notes(slide, notes_text: str):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = notes_text.strip()


def _add_header_and_footer(slide, number: int, title: str, subtitle: str, timing: str, pill: str):
    _set_bg(slide, BG_LIGHT)
    # Faixa superior azul Banestes
    _add_rect(slide, 0, 0, 13.333, 1.08, fill_color=BLUE, rounded=False)
    _add_rect(slide, 0, 1.08, 13.333, 0.06, fill_color=GREEN, rounded=False)

    # Título e subtítulo no topo
    _add_textbox(slide, 0.55, 0.14, 9.6, 0.48, title, size=24, bold=True, color=WHITE)
    _add_textbox(slide, 0.55, 0.62, 9.6, 0.36, subtitle, size=12.5, bold=False, color=BLUE_SOFT)

    # Badge de tempo + foco no canto superior direito
    badge = _add_rect(slide, 10.45, 0.22, 2.35, 0.62, fill_color=BLUE_DARK, rounded=True)
    tf = badge.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r1 = p.add_run()
    r1.text = f'{timing}  •  {pill}'
    r1.font.name = FONT
    r1.font.size = Pt(11)
    r1.font.bold = True
    r1.font.color.rgb = WHITE

    # Rodapé limpo
    _add_rect(slide, 0, 7.06, 13.333, 0.44, fill_color=WHITE, line_color=BORDER, rounded=False)
    _add_textbox(
        slide,
        0.55,
        7.13,
        9.5,
        0.28,
        'Banestes • Desafio Onboarding 72h • Resoluções BCB nº 601, 602 e 603',
        size=10.5,
        color=MUTED,
    )
    _add_textbox(slide, 11.4, 7.13, 1.4, 0.28, f'{number:02d} / 10', size=10.5, bold=True, color=BLUE, align=PP_ALIGN.RIGHT)


def _add_card(slide, left, top, width, height, heading: str, bullets: list[tuple[str, str]], *, accent: RGBColor = BLUE, fill: RGBColor = WHITE, body_size: int = 12.5):
    _add_rect(slide, left, top, width, height, fill_color=fill, line_color=BORDER, rounded=True)
    _add_rect(slide, left, top, width, 0.46, fill_color=accent, rounded=False)
    _add_textbox(slide, left + 0.14, top + 0.08, width - 0.28, 0.34, heading, size=14, bold=True, color=WHITE)
    _add_bullets(slide, left + 0.12, top + 0.56, width - 0.24, height - 0.64, bullets, size=body_size, space_after=6)


def build_presentation(output_path: Path = OUT_PPTX) -> Path:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # Estatísticas reais lidas dos 5 CSVs do CHG-60
    c1 = _count_csv_rows('01_squad1_matriz_602_603_e_log_consentimentos.csv')
    c2 = _count_csv_rows('02_squad2_matriz_elegibilidade_fit_vulnerabilidade.csv')
    c3 = _count_csv_rows('03_squad3_painel_dividas_e_alerta_40pct.csv')
    c4 = _count_csv_rows('04_squad4_log_auditavel_10_casos_ofertas.csv')
    c5 = _count_csv_rows('05_squad5_contratos_e_devolucao_pix_credito.csv')

    # =========================================================================
    # SLIDE 01 — Capa & Proposta de Valor (0:00 – 0:30)
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    _set_bg(s1, BLUE)
    _add_rect(s1, 0, 6.45, 13.333, 1.05, fill_color=BLUE_DARK, rounded=False)
    _add_rect(s1, 0, 6.36, 13.333, 0.09, fill_color=GREEN, rounded=False)

    if LOGO_PATH.exists():
        s1.shapes.add_picture(str(LOGO_PATH), Inches(0.75), Inches(0.62), height=Inches(0.78))

    pill1 = _add_rect(s1, 8.75, 0.72, 3.85, 0.52, fill_color=BLUE_DARK, rounded=True)
    tf = pill1.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = 'PITCH EXECUTIVO • 10 MINUTOS'
    r.font.name = FONT
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = WHITE

    _add_textbox(
        s1, 0.75, 1.85, 11.8, 1.5,
        'Crédito Responsável & Conformidade\nResoluções BCB nº 601, 602 e 603',
        size=40, bold=True, color=WHITE,
    )
    _add_textbox(
        s1, 0.75, 3.62, 11.4, 0.85,
        'De obrigação regulatória a capacidade corporativa reutilizável em 72 horas:\n'
        'Simulador fiel ao App Banestes + 5 Squads integrados + Raio-X da API + Auditoria de 5 anos.',
        size=18, color=BLUE_SOFT,
    )

    # 3 KPIs rápidos na capa
    for idx, (num, desc) in enumerate([
        ('100%', 'RCs 601, 602 e 603 + 3 Produtos GECRE'),
        ('5 Squads', '44 rotas OpenAPI 3.0.3 · 25 tabelas SQLite'),
        ('5 Anos', 'Trilha append-only imutável com SHA-256'),
    ]):
        x = 0.75 + idx * 4.05
        _add_rect(s1, x, 4.82, 3.75, 1.12, fill_color=BLUE_DARK, rounded=True)
        _add_textbox(s1, x + 0.18, 4.92, 3.4, 0.45, num, size=22, bold=True, color=RGBColor(0x55, 0xF0, 0xB4))
        _add_textbox(s1, x + 0.18, 5.40, 3.4, 0.45, desc, size=12, color=WHITE)

    _add_textbox(
        s1, 0.75, 6.68, 11.8, 0.6,
        'Grupo Onboarding 72h (12 integrantes)  |  [Inserir nomes da equipe]  |  Demo ao vivo: Google Colab + Cloudflare + Google Sheets',
        size=13, color=BLUE_SOFT,
    )
    _add_notes(
        s1,
        'TEMPO: 0:00 – 0:30 (30s) | APRESENTADOR 1\n\n'
        'Fala sugerida:\n'
        '"Bom dia, banca. Em 72 horas, nosso grupo não entregou apenas slides: validamos a norma com as áreas do banco, '
        'desenhamos contratos integrados entre 5 squads e colocamos no ar um simulador interativo fiel ao App Banestes, '
        'rodando no Google Colab com Raio-X da API e Fluxo em tempo real."',
    )

    # =========================================================================
    # SLIDE 02 — O Desafio Regulatório e as 2 Datas-Limite (0:30 – 1:15)
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    _add_header_and_footer(
        s2, 2,
        'O Desafio Regulatório e as 2 Datas-Limite',
        'Três resoluções complementares do Banco Central para combater o superendividamento',
        '0:45', 'Normas 40%',
    )

    _add_card(
        s2, 0.55, 1.40, 3.9, 4.1,
        'Res. BCB nº 602  •  até 31/03/2027',
        [
            ('Opt-in/Opt-out granular', 'Consentimento por modalidade sem aceite em lote e revogação imediata.'),
            ('Proteção ao vulnerável', 'Vedação de dinheiro novo para superendividados ou inadimplentes.'),
            ('Exceção regulatória', 'Permite oferta de Renegociação SEM dinheiro novo para alívio mensal.'),
            ('Orquestração auditável', 'Decisões PERMITIR / ALERTAR / SUPRIMIR com guarda de 5 anos.'),
        ],
        accent=BLUE,
    )
    _add_card(
        s2, 4.72, 1.40, 3.9, 4.1,
        'Res. BCB nº 601  •  até 01/07/2027',
        [
            ('Painel de Dívidas', 'Consolidação Core Banestes + SCR (mês anterior) + Open Finance (hoje).'),
            ('Simulador obrigatório', 'Art. 5º e 6º: simular custo, comprometimento e ciência formal antes de contratar.'),
            ('Alertas automáticos', 'Art. 7º: Suitability, Affordability, endividamento e gatilho de 40%.'),
            ('Guarda de 5 anos', 'Art. 8º: registros e documentação disponíveis ao Banco Central.'),
        ],
        accent=GREEN,
    )
    _add_card(
        s2, 8.88, 1.40, 3.9, 4.1,
        'Res. BCB nº 603  •  até 01/07/2027',
        [
            ('Consentimento específico', 'Autorização separada para ofertas e uso de Crédito no Pix.'),
            ('Carência real de 24h', 'Bloqueio efetivo entre o aceite do cliente e a liberação do limite.'),
            ('Devolução via SPI', 'Estorno de Pix-Crédito propagado ao SPI com recomposição do limite.'),
            ('Zero encargo no estorno', 'Tarifa R$ 0,00 e bloqueio contra devolução duplicada (HTTP 409).'),
        ],
        accent=BLUE_DARK,
    )

    # Faixa inferior: 3 Produtos PF obrigatórios GECRE
    _add_rect(s2, 0.55, 5.75, 12.23, 1.08, fill_color=BLUE_SOFT, line_color=BLUE, rounded=True)
    _add_textbox(
        s2, 0.8, 5.84, 11.7, 0.34,
        '3 Produtos PF Prioritários da GECRE — 100% Implementados e Testados de Ponta a Ponta:',
        size=13.5, bold=True, color=BLUE,
    )
    _add_textbox(
        s2, 0.8, 6.24, 11.7, 0.45,
        '1. Saque FGTS (bloqueio externo na Caixa)     •     2. Crédito no Pix / Pix Parcelado + Devolução SPI     •     3. Financiamento de Veículos/Bens (LTV ≤ 80%)',
        size=13.5, bold=True, color=BLUE_DARK,
    )
    _add_notes(
        s2,
        'TEMPO: 0:30 – 1:15 (45s) | APRESENTADOR 1\n\n'
        'Fala sugerida:\n'
        '"O Banco Central atacou o superendividamento com três peças complementares e duas datas inegociáveis: '
        '31/03/2027 para governança de ofertas (RC 602) e 01/07/2027 para o Painel de Dívidas (RC 601) e Crédito no Pix (RC 603). '
        'Toda a nossa solução foi construída em torno dessas três normas e dos 3 produtos prioritários da GECRE: '
        'Saque FGTS, Crédito no Pix e Financiamento de Veículos/Bens."',
    )

    # =========================================================================
    # SLIDE 03 — Missão de Campo: Evidências das 6 Áreas (1:15 – 2:30)
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    _add_header_and_footer(
        s3, 3,
        'Missão de Campo: Validação com as 6 Áreas do Banestes',
        'Substituir os colchetes abaixo pelos nomes reais coletados em matriz-evidencias-areas.csv',
        '1:15', 'Campo 30%',
    )

    areas = [
        ('GECAN • Canais Digitais', '[Nome Real / Cargo]', 'Linguagem amigável no smartphone sem jargão técnico; atalho rápido em Menu → Preferências de Ofertas.', BLUE),
        ('GECEL • Empréstimos / Consignado', '[Nome Real / Cargo]', 'Critérios por vínculo profissional e separação clara entre oferta ativa e solicitação espontânea.', BLUE_DARK),
        ('GEMEP • Meios de Pagamento / Pix', '[Nome Real / Cargo]', 'Carência real de 24h no Crédito no Pix e devolução via SPI com recomposição imediata de limite.', GREEN),
        ('GECRE • Crédito PF', '[Nome Real / Cargo]', 'Foco nos 3 produtos obrigatórios: Saque FGTS, Crédito no Pix e Veículos/Bens (entrada mín. 20%).', BLUE),
        ('Riscos • Política de Crédito', '[Nome Real / Cargo]', 'Teto prudencial de 40%, mínimo existencial R$ 600,00 e bloqueio pro-forma em /contratar.', AMBER),
        ('Compliance / Jurídico', '[Nome Real / Cargo]', 'Tabelas append-only imutáveis de 5 anos, SHA-256, correlation_id e versões de termos auditáveis.', RED),
    ]
    for idx, (area, contato, decisao, accent) in enumerate(areas):
        col = idx % 3
        row = idx // 3
        x = 0.55 + col * 4.17
        y = 1.42 + row * 2.74
        _add_card(
            s3, x, y, 3.9, 2.48,
            area,
            [('Contato validado', contato), ('Decisão aplicada', decisao)],
            accent=accent, body_size=12,
        )

    _add_notes(
        s3,
        'TEMPO: 1:15 – 2:30 (1m15s) | APRESENTADOR 2 (MISSÃO DE CAMPO)\n\n'
        'ANTES DA APRESENTAÇÃO: Preencher os 6 campos [Nome Real / Cargo] diretamente no Google Slides com os contatos reais da matriz-evidencias-areas.csv.\n\n'
        'Fala sugerida:\n'
        '"Seguindo a regra do desafio de que nenhuma entrega se sustenta sem conversa real com as áreas, ouvimos '
        'GECAN, GECEL, GEMEP, GECRE, Riscos e Compliance. Cada ajuste do nosso simulador — da carência de 24h no Pix '
        'ao texto limpo no smartphone — nasceu diretamente dessas validações."',
    )

    # =========================================================================
    # SLIDE 04 — Arquitetura dos 5 Squads + Medallion + 5 Anos (2:30 – 3:30)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    _add_header_and_footer(
        s4, 4,
        'Arquitetura dos 5 Squads + Pipeline Medallion + Guarda 5 Anos',
        'Contratos REST OpenAPI 3.0.3 (44 caminhos / 46 operações) e capacidade corporativa reutilizável',
        '1:00', 'Arquitetura',
    )

    squads = [
        ('Squad 1\nConsentimento', 'Opt-in 602/603, carência 24h e autorizações Open Finance, SCR e Caixa.', BLUE),
        ('Squad 2\nSuitability', 'Fit por produto, bloqueio a vulneráveis e exceção de Renegociação.', BLUE_DARK),
        ('Squad 3\nAffordability', 'Painel 601 reutilizável: Bronze → Silver (dedupe) → Gold + alerta 40%.', GREEN),
        ('Squad 4\nOrquestrador', 'Chama Squads 1 + 3 + 2 via HTTP e decide PERMITIR / ALERTAR / SUPRIMIR.', AMBER),
        ('Squad 5\nLiquidação', 'Saque FGTS (Caixa), Veículos/Bens e Pix-Crédito + Devolução SPI.', RED),
    ]
    for idx, (stitle, sdesc, accent) in enumerate(squads):
        x = 0.55 + idx * 2.48
        _add_rect(s4, x, 1.42, 2.30, 2.45, fill_color=WHITE, line_color=BORDER, rounded=True)
        _add_rect(s4, x, 1.42, 2.30, 0.72, fill_color=accent, rounded=False)
        _add_textbox(s4, x + 0.1, 1.48, 2.1, 0.62, stitle, size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
        _add_textbox(s4, x + 0.12, 2.26, 2.06, 1.5, sdesc, size=11.5, color=INK)

    # Camada Medallion + Auditoria 5 anos
    _add_card(
        s4, 0.55, 4.15, 6.0, 2.65,
        'Capacidade Reutilizável — Arquitetura Medallion (Res. 601)',
        [
            ('Bronze (datalake_bronze_raw)', 'Ingestão bruta de Core Banestes, Open Finance e SCR.'),
            ('Silver (datalake_silver_dividas)', 'Normalização e deduplicação por chave canônica (sem soma dupla).'),
            ('Gold (semantic_painel_dividas)', 'Single Source of Truth consumida por App, Motor e Orquestrador.'),
        ],
        accent=GREEN, body_size=12,
    )
    _add_card(
        s4, 6.78, 4.15, 6.0, 2.65,
        'Governança, Segurança e Escalabilidade entre Devs',
        [
            ('Guarda Imutável 5 Anos', 'Triggers append-only bloqueiam UPDATE/DELETE + UUID + SHA-256.'),
            ('Arquitetura Modular', 'app/modalidades/<produto>.py isolado para trabalho paralelo de devs.'),
            ('Qualidade Verificada', '25 tabelas SQLite, 58 testes automatizados (BDD + Chromium) e zero PII.'),
        ],
        accent=BLUE_DARK, body_size=12,
    )

    _add_notes(
        s4,
        'TEMPO: 2:30 – 3:30 (1m00s) | APRESENTADOR 3 (TECH)\n\n'
        'Fala sugerida:\n'
        '"Nosso diferencial técnico é tratar o Painel de Dívidas não como uma telinha isolada, mas como uma capacidade '
        'corporativa reutilizável em arquitetura Medallion (Bronze, Silver com deduplicação Open Finance + SCR, e Gold). '
        'O mesmo endpoint abastece o App, o Motor de Crédito e o Orquestrador de Ofertas — tudo documentado em OpenAPI 3.0.3 '
        'com 58 testes automatizados."',
    )

    # =========================================================================
    # SLIDE 05 — Demo Ao Vivo (Parte 1): Consentimento 602/603 e Carência 24h
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    _add_header_and_footer(
        s5, 5,
        'Demo Ao Vivo (Parte 1): Consentimento 602/603 e Carência 24h',
        'Trocar para a aba do Simulador no Google Colab / Cloudflare Tunnel',
        '1:15', 'Demo 1/3',
    )
    _add_card(
        s5, 0.55, 1.45, 7.65, 5.25,
        'Roteiro ao vivo na tela — Mariana Boa Pagadora',
        [
            ('Passo 1 · Preferências granulares', 'Entrar com Mariana → popup "Preferência de Ofertas" sem aceite em lote; marcar Consignado + Crédito no Pix.'),
            ('Passo 2 · Carência real de 24h (Res. 603)', 'Abrir Pix e tentar pagar com Cartão de crédito imediatamente → bloqueio HTTP 403 CARENCIA_24H_ATIVA.'),
            ('Passo 3 · Avançar +24h ao vivo', 'Clicar em Opções → Avançar +24h (Res. 603) → data na barra do celular muda de 01/07/2027 para 02/07/2027.'),
            ('Passo 4 · Liberação confirmada', 'Cartão no Pix é liberado imediatamente após cumprir as 24h regulamentares.'),
        ],
        accent=BLUE, body_size=13.5,
    )
    _add_card(
        s5, 8.45, 1.45, 4.33, 5.25,
        'O que apontar no Raio-X',
        [
            ('Fluxo em tempo real', 'Chamadas HTTP encadeadas aparecendo bloco a bloco no centro da tela.'),
            ('Envelope de 5 anos', 'evidencia_id, correlation_id, carencia_ate, retencao_ate (+5 anos) e hash_sha256.'),
            ('Linguagem limpa', 'Cliente vê texto simples no celular; equipe técnica vê a prova completa no Raio-X.'),
        ],
        accent=BLUE_DARK, fill=BLUE_SOFT, body_size=13,
    )
    _add_notes(
        s5,
        'TEMPO: 3:30 – 4:45 (1m15s) | DEMO AO VIVO — PARTE 1\n\n'
        '1. Compartilhar a aba do navegador com o Simulador (URL pública Cloudflare do Colab).\n'
        '2. Entrar com Mariana Boa Pagadora -> salvar Consignado + Crédito no Pix.\n'
        '3. Ir em Pix -> tentar Cartão de crédito -> mostrar bloqueio HTTP 403 CARENCIA_24H_ATIVA.\n'
        '4. Clicar em Opções -> Avançar +24h (Res. 603) -> mostrar data mudar de 01/07/2027 para 02/07/2027 e o cartão liberar.\n'
        'Frase-chave: "Reparem no Fluxo em tempo real no centro e no JSON assinado com retenção de 5 anos à direita."',
    )

    # =========================================================================
    # SLIDE 06 — Demo Ao Vivo (Parte 2): Painel 601 (40%) e Orquestrador 602
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    _add_header_and_footer(
        s6, 6,
        'Demo Ao Vivo (Parte 2): Painel de Dívidas 601 e Orquestrador 602',
        'Consolidação sob demanda (Open Finance + SCR) e proteção a clientes vulneráveis',
        '1:15', 'Demo 2/3',
    )
    _add_card(
        s6, 0.55, 1.45, 6.0, 5.25,
        'Painel de Dívidas (Res. 601 · Carlos Devedor)',
        [
            ('Trocar perfil', 'Entrar com Carlos Devedor (comprometimento 50% + atraso ativo).'),
            ('Conexão sob demanda', 'Conectar Open Finance e SCR via modal auditável → cards ↗ EXTERNO no Fluxo.'),
            ('Deduplicação Silver', 'Contratos sobrepostos entre Open Finance e SCR removidos sem contagem dupla.'),
            ('Alertas Art. 7º', 'Gatilho automático de 40% + gráficos de evolução + simulador de custos.'),
        ],
        accent=GREEN, body_size=13,
    )
    _add_card(
        s6, 6.78, 1.45, 6.0, 5.25,
        'Motor Orquestrador de Ofertas (Res. 602)',
        [
            ('Disparo vedado (dinheiro novo)', 'Clicar em "Crédito Pessoal" abaixo do celular → HTTP 403 SUPRIMIR (VEDACAO_DINHEIRO_NOVO_VULNERAVEL).'),
            ('Encadeamento real', 'Fluxo mostra Squad 4 chamando Squad 1 + Squad 3 + Squad 2 via HTTP.'),
            ('Exceção permitida', 'Clicar em "Renegociação (sem dinheiro novo)" → HTTP 200 PERMITIR + sino na Home.'),
            ('Auditoria 5 anos', 'Abrir Opções → Log de Ofertas (5 anos) exibindo todas as decisões.'),
        ],
        accent=AMBER, body_size=13,
    )
    _add_notes(
        s6,
        'TEMPO: 4:45 – 6:00 (1m15s) | DEMO AO VIVO — PARTE 2\n\n'
        '1. Trocar para Carlos Devedor -> abrir Painel de Dívidas -> conectar Open Finance e SCR (apontar cards ↗ EXTERNO).\n'
        '2. Abaixo do celular, clicar em "Crédito Pessoal" -> mostrar SUPRIMIR (HTTP 403) e o encadeamento dos 3 squads no Fluxo.\n'
        '3. Clicar em "Renegociação (sem dinheiro novo)" -> mostrar PERMITIR (HTTP 200), badge no sino e abrir Opções -> Log de Ofertas (5 anos).',
    )

    # =========================================================================
    # SLIDE 07 — Demo Ao Vivo (Parte 3): 3 Produtos GECRE + Devolução SPI
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    _add_header_and_footer(
        s7, 7,
        'Demo Ao Vivo (Parte 3): 3 Produtos GECRE + Devolução SPI',
        'Liquidação atômica, integração com órgãos externos e ciência formal obrigatória',
        '1:00', 'Demo 3/3',
    )
    _add_card(
        s7, 0.55, 1.45, 3.9, 5.25,
        '1. Crédito no Pix + SPI',
        [
            ('Efetivação', 'Mariana envia Pix no cartão de R$ 50,00 (após carência de 24h).'),
            ('Estorno via SPI', 'Pix → Meus Pix no cartão → Solicitar devolução (estorno).'),
            ('Integração externa', 'Card ↗ EXTERNO · SPI · Bacen no Fluxo.'),
            ('Recomposição imediata', 'Limite do cartão restaurado com tarifa R$ 0,00; duplicidade bloqueada (409).'),
        ],
        accent=BLUE_DARK, body_size=12.5,
    )
    _add_card(
        s7, 4.72, 1.45, 3.9, 5.25,
        '2. Veículos / Bens',
        [
            ('Regras GECRE', 'Entrada mínima 20% (LTV ≤ 80%), prazo 6–60x, taxa 1,45% a.m.'),
            ('Painel obrigatório', 'Simulação encadeia POST /painel-dividas/2/simular (Art. 5º).'),
            ('Ciência formal', 'Botão Contratar só habilita após aceite explícito (Art. 6º).'),
            ('Bloqueio prudencial', 'Carlos (vulnerável) é bloqueado com HTTP 422; Mariana gera 48 parcelas.'),
        ],
        accent=BLUE, body_size=12.5,
    )
    _add_card(
        s7, 8.88, 1.45, 3.9, 5.25,
        '3. Saque FGTS',
        [
            ('Consulta externa', 'Autorização explícita + consulta ↗ EXTERNO · Caixa.'),
            ('Simulação integrada', '1 a 3 parcelas anuais vinculadas ao Painel de Dívidas.'),
            ('Bloqueio na Caixa', 'Contratação chama POST /external/caixa/v1/fgts/{id}/bloquear.'),
            ('Módulo referência', 'Isolado em app/modalidades/saque_fgts.py como molde para os devs.'),
        ],
        accent=GREEN, body_size=12.5,
    )
    _add_notes(
        s7,
        'TEMPO: 6:00 – 7:00 (1m00s) | DEMO AO VIVO — PARTE 3\n\n'
        '1. Com Mariana, fazer Pix no cartão de R$ 50,00 -> ir em Pix -> Meus Pix no cartão -> Solicitar devolução -> apontar ↗ EXTERNO · SPI · Bacen e limite recomposto.\n'
        '2. Ir em Empréstimos -> Financiamento de Veículos/Bens -> simular 30.000 com entrada 6.000 em 48x -> marcar ciência formal e contratar (48 parcelas).\n'
        '3. Citar Saque FGTS já integrado com ↗ EXTERNO · Caixa e pronto como módulo de referência para a equipe.',
    )

    # =========================================================================
    # SLIDE 08 — Evidências Auditáveis no Google Sheets (7:00 – 8:00)
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    _add_header_and_footer(
        s8, 8,
        'Evidências Auditáveis no Google Sheets (5 Abas Reais)',
        'CSVs gerados automaticamente pela API real (docs/entregaveis-sheets/) — zero dado inventado ou PII',
        '1:00', 'Auditoria',
    )

    abas = [
        ('Aba 1 · Squad 1 (Consentimentos)', f'{c1} registros', 'Consentimentos 602/603, revogações e autorizações Open Finance, SCR e Caixa.', BLUE),
        ('Aba 2 · Squad 2 (Suitability)', f'{c2} cenários', 'Matriz Perfil × Produto × Vulnerabilidade × Fit + exceção de Renegociação.', BLUE_DARK),
        ('Aba 3 · Squad 3 (Painel 601)', f'{c3} simulações', 'Medallion Bronze → Silver → Gold + comparações abaixo e acima de 40%.', GREEN),
        ('Aba 4 · Squad 4 (Log Ofertas)', f'{c4} casos reais', '10 casos RC 602 + 2 casos RC 603 (PERMITIR / ALERTAR / SUPRIMIR) + SHA-256.', AMBER),
        ('Aba 5 · Squad 5 (Contratos & SPI)', f'{c5} operações', 'Saque FGTS, Veículos/Bens, Devolução SPI (R$ 0,00) e bloqueio 409.', RED),
    ]
    for idx, (atitle, acount, adesc, accent) in enumerate(abas):
        y = 1.38 + idx * 1.07
        _add_rect(s8, 0.55, y, 7.85, 0.94, fill_color=WHITE, line_color=BORDER, rounded=True)
        _add_rect(s8, 0.55, y, 0.16, 0.94, fill_color=accent, rounded=False)
        _add_textbox(s8, 0.85, y + 0.08, 4.9, 0.34, atitle, size=13.5, bold=True, color=BLUE_DARK)
        _add_textbox(s8, 0.85, y + 0.44, 7.3, 0.40, adesc, size=11.5, color=MUTED)
        pill = _add_rect(s8, 6.72, y + 0.14, 1.52, 0.34, fill_color=accent, rounded=True)
        tf = pill.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = acount
        r.font.name = FONT
        r.font.size = Pt(10.5)
        r.font.bold = True
        r.font.color.rgb = WHITE

    # Área lateral reservada para print das abas no Google Sheets
    _add_rect(s8, 8.65, 1.38, 4.13, 5.23, fill_color=BLUE_SOFT, line_color=BLUE, rounded=True)
    _add_textbox(s8, 8.9, 1.65, 3.63, 0.45, 'Área para Print do Google Sheets', size=14.5, bold=True, color=BLUE, align=PP_ALIGN.CENTER)
    _add_bullets(
        s8, 8.85, 2.25, 3.73, 4.1,
        [
            ('Como importar (2 min)', 'Google Sheets → Arquivo → Importar → Upload dos 5 CSVs em docs/entregaveis-sheets/.'),
            ('100% Rastreável', 'Cada linha traz evidencia_id, correlation_id, retencao_ate (+5 anos) e hash_sha256.'),
            ('Dica visual', 'Substitua esta caixa por um print real da Aba 4 (12 casos auditados) antes da banca.'),
        ],
        size=12, space_after=10,
    )
    _add_notes(
        s8,
        'TEMPO: 7:00 – 8:00 (1m00s) | APRESENTADOR 3 / QA\n\n'
        'Fala sugerida:\n'
        '"Todas as planilhas do nosso Google Sheets foram geradas automaticamente pela API real — zero dado inventado '
        'manualmente e zero dado pessoal real. Cada linha carrega evidencia_id, correlation_id, retenção de 5 anos e SHA-256."',
    )

    # =========================================================================
    # SLIDE 09 — Roadmap 2026–2027 (8:00 – 9:00)
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    _add_header_and_footer(
        s9, 9,
        'Roadmap 2026–2027: Entregas antes das Datas-Limite do BCB',
        'Execução faseada por ondas garantindo margem de segurança regulatória',
        '1:00', 'Roadmap',
    )

    # Marcos regulatórios destacados no topo
    _add_rect(s9, 0.55, 1.40, 5.95, 0.72, fill_color=RED_SOFT, line_color=RED, rounded=True)
    _add_textbox(s9, 0.75, 1.56, 5.55, 0.42, 'MARCO 1: 31/03/2027 — Vigência obrigatória Res. BCB nº 602', size=13.5, bold=True, color=RED, align=PP_ALIGN.CENTER)

    _add_rect(s9, 6.83, 1.40, 5.95, 0.72, fill_color=GREEN_SOFT, line_color=GREEN, rounded=True)
    _add_textbox(s9, 7.03, 1.56, 5.55, 0.42, 'MARCO 2: 01/07/2027 — Vigência obrigatória RCs 601 e 603', size=13.5, bold=True, color=GREEN, align=PP_ALIGN.CENTER)

    _add_card(
        s9, 0.55, 2.38, 3.9, 4.35,
        'Onda 1 • Q3–Q4/2026 (RC 602)',
        [
            ('Hub de Consentimento', 'Squad 1 em produção no App e Internet Banking.'),
            ('Suitability & Orquestrador', 'Squads 2 e 4 bloqueando dinheiro novo a vulneráveis.'),
            ('Trilha WORM 5 anos', 'Storage imutável corporativo (Object Lock).'),
            ('Meta', 'Go-Live antecipado antes de 31/03/2027.'),
        ],
        accent=BLUE, body_size=12.5,
    )
    _add_card(
        s9, 4.72, 2.38, 3.9, 4.35,
        'Onda 2 • Q1–Q2/2027 (RCs 601/603)',
        [
            ('Data Lake Medallion', 'Pipeline produtivo Core + SCR mensal + Open Finance.'),
            ('Painel de Dívidas 601', 'Simulador obrigatório + alertas automáticos de 40%.'),
            ('Crédito no Pix 603', 'Carência real de 24h + Devolução SPI sem encargo.'),
            ('Meta', 'Go-Live antecipado antes de 01/07/2027.'),
        ],
        accent=GREEN, body_size=12.5,
    )
    _add_card(
        s9, 8.88, 2.38, 3.9, 4.35,
        'Onda 3 • Pós-Jul/2027 (Escala)',
        [
            ('Expansão modular', 'Demais modalidades PF plugadas via app/modalidades/.'),
            ('Reuso corporativo', 'Agências, CRM e Mesa de Crédito consumindo a mesma API Gold.'),
            ('Monitoramento contínuo', 'KPIs de inadimplência e eficácia de renegociação.'),
            ('Valor', 'Conformidade convertida em vantagem competitiva.'),
        ],
        accent=BLUE_DARK, body_size=12.5,
    )
    _add_notes(
        s9,
        'TEMPO: 8:00 – 9:00 (1m00s) | APRESENTADOR 1 ou 2\n\n'
        'Fala sugerida:\n'
        '"Nosso plano de execução respeita com folga os dois marcos do Banco Central: entregamos toda a governança de '
        'ofertas e a trilha WORM de 5 anos antes de 31/03/2027, e o Painel de Dívidas Medallion com Crédito no Pix e '
        'estorno SPI antes de 01/07/2027. Depois disso, a mesma arquitetura modular escala para toda a prateleira PF."',
    )

    # =========================================================================
    # SLIDE 10 — Conclusão, Diferenciais e Q&A (9:00 – 10:00)
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    _set_bg(s10, BLUE_DARK)
    _add_rect(s10, 0, 0, 13.333, 0.14, fill_color=GREEN, rounded=False)
    _add_rect(s10, 0, 6.95, 13.333, 0.55, fill_color=BLUE, rounded=False)

    if LOGO_PATH.exists():
        s10.shapes.add_picture(str(LOGO_PATH), Inches(0.65), Inches(0.45), height=Inches(0.62))

    _add_textbox(
        s10, 0.65, 1.32, 12.0, 0.85,
        'Proteção real para o cliente. Agilidade real para os squads.',
        size=32, bold=True, color=WHITE,
    )

    pillars = [
        ('1. 100% Aderente às 3 Normas', 'RCs 601, 602 e 603 + 3 produtos PF obrigatórios da GECRE (Saque FGTS, Crédito no Pix + SPI, Veículos/Bens).'),
        ('2. Arquitetura Pronta para Escalar', '5 Squads desacoplados, OpenAPI 3.0.3 (44/46), Medallion Bronze/Silver/Gold e 58 testes automatizados.'),
        ('3. Governança & Missão de Campo', 'Validação com GECAN, GECEL, GEMEP, GECRE, Riscos e Compliance + guarda imutável de 5 anos (SHA-256).'),
        ('4. Transparência Executiva Total', 'Demo ao vivo no Google Colab/Cloudflare + 5 abas auditáveis no Google Sheets + documentação no Confluence.'),
    ]
    for idx, (ptitle, pdesc) in enumerate(pillars):
        col = idx % 2
        row = idx // 2
        x = 0.65 + col * 6.15
        y = 2.42 + row * 1.95
        _add_rect(s10, x, y, 5.85, 1.68, fill_color=RGBColor(0x13, 0x2A, 0x62), line_color=BLUE, rounded=True)
        _add_textbox(s10, x + 0.22, y + 0.18, 5.4, 0.42, ptitle, size=15.5, bold=True, color=RGBColor(0x55, 0xF0, 0xB4))
        _add_textbox(s10, x + 0.22, y + 0.66, 5.4, 0.90, pdesc, size=12.5, color=WHITE)

    _add_textbox(
        s10, 0.65, 7.06, 10.5, 0.34,
        'Obrigado, banca! Estamos à disposição para perguntas (Q&A).   •   Prazos BCB: 31/03/2027 (RC 602) | 01/07/2027 (RCs 601 e 603)',
        size=12.5, bold=True, color=WHITE,
    )
    _add_textbox(s10, 11.4, 7.06, 1.3, 0.34, '10 / 10', size=11, bold=True, color=BLUE_SOFT, align=PP_ALIGN.RIGHT)

    _add_notes(
        s10,
        'TEMPO: 9:00 – 10:00 (1m00s) | FECHAMENTO + BANCO DE Q&A\n\n'
        'Fala de encerramento:\n'
        '"Com isso, o Banestes transforma três resoluções complexas do Banco Central em proteção real para o cliente e '
        'agilidade para os squads. Estamos à disposição para perguntas da banca!"\n\n'
        '--- RESPOSTAS RÁPIDAS PARA Q&A ---\n'
        '1) Por que Medallion (Bronze -> Silver -> Gold)? Open Finance traz posição de hoje e SCR traz último dia do mês anterior; '
        'Bronze guarda a prova bruta de 5 anos, Silver deduplica por chave canônica e Gold fornece a métrica única.\n'
        '2) Como proteger vulnerável sem travar renegociação? Dinheiro novo é suprimido (403); RENEGOCIACAO_SEM_DINHEIRO_NOVO '
        '(valor 0,00) aciona a exceção explícita da Res. 602 (200 PERMITIR).\n'
        '3) Por que existe o botão Avançar +24h? Para provar o bloqueio real de carência (403) e a liberação após 24h na mesma demo '
        'de 10 minutos, mantendo o relógio UTC real intacto nas evidências de auditoria.\n'
        '4) Como garantir guarda de 5 anos? Triggers append-only + UUID + correlation_id + retencao_ate (+5 anos) + SHA-256; '
        'em produção evolui para WORM / Object Lock corporativo.',
    )

    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_path))
    return output_path


if __name__ == '__main__':
    out = build_presentation()
    print(f'Apresentação gerada com sucesso: {out} ({out.stat().st_size / 1024:.1f} KB)')
