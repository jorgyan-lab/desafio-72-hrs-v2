"""Jornadas renderizadas com a base simples e servidor HTTP real."""
from pathlib import Path
import pytest
from playwright.sync_api import sync_playwright,expect

@pytest.fixture(scope='module')
def browser():
    with sync_playwright() as p:
        browser=p.chromium.launch()
        try:yield browser
        finally:browser.close()

@pytest.fixture
def page(browser,demo):
    page=browser.new_page(viewport={'width':1920,'height':1080})
    page.set_default_timeout(10000)
    errors=[];page.on('pageerror',lambda error:errors.append(str(error)))
    page.goto(demo.url);page.wait_for_function('state.clients.length === 3')
    try:yield page
    finally:
        assert errors==[]
        page.close()

def enter(page, dismiss_offers=True):
    page.get_by_role('button',name='Entrar',exact=True).click()
    page.locator('.home-top').wait_for()
    if dismiss_offers and page.locator('#offer-consent-modal').count():
        page.locator('#offer-consent-modal [data-action="dismiss-offer-modal"]').click()
        page.locator('#offer-consent-modal').wait_for(state='detached')

def seq_http_go(page):
    return page.locator('#seq-svg .seq-step[data-step-kind="req"], #seq-svg .seq-step[data-step-kind="ext"]')

def seq_ext_go(page):
    return page.locator('#seq-svg .seq-step[data-step-kind="ext"]')

def seq_text(page):
    endpoints = page.locator('#seq-svg .seq-step').evaluate_all('(els)=>els.map(e=>e.dataset.endpoint||"").join("\\n")')
    return page.locator('#sequence-canvas').inner_text() + '\n' + endpoints

def test_ca83_ca87_login_has_real_http_children_and_no_offer_notice(page):
    assert page.get_by_text('Olá, Carlos Devedor',exact=True).is_visible()
    assert page.locator('#phone-date').inner_text()=='01/07/2027'
    assert seq_http_go(page).count()==0
    enter(page, dismiss_offers=False)
    expect(seq_http_go(page)).to_have_count(3)
    assert '/sessao/entrar' in seq_text(page)
    assert '/clientes/1/contas' not in seq_text(page)
    assert '/clientes/1/preferencias-ofertas' in seq_text(page)
    expect(page.locator('#seq-svg .seq-step[data-direction="back"]')).not_to_have_count(0)
    expect(page.locator('#offer-consent-modal')).to_be_visible()
    expect(page.locator('#offer-consent-title')).to_have_text('Preferência de Ofertas')
    page.locator('#offer-consent-modal [data-action="dismiss-offer-modal"]').click()
    assert page.get_by_role('button',name='Depositar',exact=True).count()==0
    assert page.get_by_role('button',name='Sacar',exact=True).count()==0
    expect(page.locator('.quick-actions button')).to_have_count(6)
    expect(page.locator('.quick-actions button span')).to_have_text(['Extrato','Pix','Cartões','Empréstimos','Preferências','Minhas contas'])
    expect(page.locator('.debt-banner')).to_contain_text('Painel de Dívidas')
    expect(page.locator('.home-screen > button.secondary')).to_have_count(0)
    expect(page.locator('.balance button use')).to_have_attribute('href','#icon-eye')
    page.locator('.balance button').click()
    expect(page.locator('.balance strong')).to_have_text('R$ •••••')
    expect(page.locator('.balance button use')).to_have_attribute('href','#icon-eye-off')
    page.locator('.balance button').click()
    seq_http_go(page).first.click()
    expect(page.locator('#inspector-dialog')).to_be_visible()
    assert '1000.00' in page.locator('#inspector-content').inner_text()
    page.locator('#close-inspector').click()

def test_ca91_menu_without_deposit_withdraw_and_pix_flow(page):
    enter(page)
    page.locator('#home-menu').click()
    expect(page.locator('.menu-row span')).to_have_text(['Início','Meu perfil','Preferências de Ofertas','Painel de Dívidas','Autorizações externas','Minhas contas','Extrato','Pix','Cartões e limites','Empréstimos e parcelas'])
    page.locator('.menu-row[data-action="pix"]').click()
    page.get_by_role('button',name='Conferir destinatário',exact=True).click()
    page.get_by_role('button',name='Sim, confirmar Pix',exact=True).click()
    page.get_by_role('button',name='Ver extrato',exact=True).click()
    expect(page.locator('.phone-body')).to_contain_text('975,00')
    expect(page.locator('.phone-body')).to_contain_text('Pix enviado')

def test_ca83_ca86_without_account_can_read_cards_and_loans(page, without_account):
    page.get_by_role('button',name='Trocar',exact=True).click()
    page.locator('[data-client="3"]').click();enter(page)
    expect(page.get_by_role('button',name='Pix',exact=True)).to_be_disabled()
    page.get_by_role('button',name='Cartões',exact=True).click()
    expect(page.locator('.phone-body')).to_contain_text('5.000,00')
    page.get_by_role('button',name='Voltar',exact=True).first.click()
    page.get_by_role('button',name='Empréstimos',exact=True).click()
    page.locator('[data-action="contracts"]').click()
    page.get_by_role('button',name='Visualizar parcelas ›',exact=True).click()
    expect(page.locator('.phone-body .contract-item')).to_have_count(3)
    page.get_by_role('button',name='Voltar',exact=True).first.click()
    expect(page.locator('.phone-body')).to_contain_text('Sem conta de destino')

def test_ca83_multiple_accounts_and_local_android(page):
    enter(page)
    page.locator('.quick-actions [data-action="accounts"]').click()
    expect(page.locator('#accounts-modal')).to_be_visible()
    assert '/clientes/1/contas' in seq_text(page)
    expect(page.locator('#accounts-modal [data-account]')).to_have_count(1)
    expect(page.locator('#accounts-modal')).to_contain_text('Conta corrente · 900001-0')
    page.locator('#accounts-modal [data-account="1"]').click()
    expect(page.locator('#accounts-modal')).to_have_count(0)
    expect(page.locator('.balance')).to_contain_text('1.000,00')
    page.get_by_role('button',name='Home — Área de Trabalho',exact=True).click()
    assert page.locator('.desktop-apps button').count()==1
    page.get_by_role('button',name='Banestes',exact=True).click()
    expect(page.locator('.home-top')).to_contain_text('900001-0')

def test_ca87_history_inspection_and_reset(page):
    enter(page)
    expect(seq_http_go(page)).to_have_count(3)
    page.locator('.tools summary').click();page.locator('#open-history').click()
    before=seq_text(page)
    page.locator('[data-history]').last.click()
    expect(page.locator('#inspector-dialog')).to_be_visible()
    page.locator('#close-inspector').click()
    assert seq_text(page)==before
    page.locator('.tools summary').click();page.get_by_role('button',name='Resetar Demo',exact=True).click()
    page.get_by_role('button',name='Confirmar reinício',exact=True).click()
    page.get_by_role('button',name='Entrar',exact=True).wait_for()
    assert seq_http_go(page).count()==0
    assert page.locator('#history-count').text_content()=='0 chamadas'

def test_ca88_responsive_fonts_and_inert_json(page):
    for width,height in [(1920,1080),(1440,900),(1280,720),(390,844)]:
        page.set_viewport_size({'width':width,'height':height})
        assert page.locator('.phone').is_visible()
        assert page.locator('#diagram-panel').is_visible()
        assert page.locator('body').evaluate('(e)=>e.scrollWidth')<=width+1
    assert 'Nunito' in page.locator('body').evaluate('(e)=>getComputedStyle(e).fontFamily')
    rendered = page.evaluate("highlight({texto:'<img src=x onerror=alert(1)>'})")
    assert '<img' not in rendered and '&lt;img' in rendered


def test_ca89_01_switch_profiles_and_inspect_loans(page):
    phone = page.locator('#screen')
    profiles = [
        ('Carlos Devedor', '1.000,00', 'Em atraso', ['Atrasada', 'Pendente', 'Pendente']),
        ('Mariana Boa Pagadora', '2.000,00', 'Quitado', ['Paga'] * 3),
        ('Pedro Poupador', '50.000,00', None, []),
    ]
    for name, balance, status, installments in profiles:
        page.get_by_role('button', name='Trocar', exact=True).click()
        expect(phone.locator('.account-option strong')).to_have_text([p[0] for p in profiles])
        phone.get_by_text(name, exact=True).click()
        expect(phone.locator('.login-details')).to_contain_text(name)
        enter(page)
        expect(phone.locator('.identity')).to_contain_text(name)
        expect(phone.locator('.balance strong')).to_contain_text(balance)
        expect(seq_http_go(page)).to_have_count(3)
        assert '/sessao/entrar' in seq_text(page)
        assert '/preferencias-ofertas' in seq_text(page)
        phone.get_by_role('button', name='Empréstimos', exact=True).click()
        phone.locator('[data-action="contracts"]').click()
        if status:
            expect(phone.locator('.loan-status')).to_have_text(status)
            phone.get_by_role('button', name='Visualizar parcelas ›').click()
            expect(phone.locator('.loan-status')).to_have_text(installments)
            expect(phone.get_by_text('Pago em', exact=False)).to_have_count(3 if status == 'Quitado' else 0)
            phone.get_by_role('button', name='Voltar', exact=True).click()
        else:
            expect(phone).to_contain_text('Nenhum empréstimo cadastrado.')
            expect(phone.locator('[data-loan]')).to_have_count(0)
        phone.get_by_role('button', name='Voltar', exact=True).click()
        phone.get_by_role('button', name='Voltar', exact=True).click()
        phone.get_by_role('button', name='Sair', exact=True).click()


def test_reset_reloads_previous_demo_names(page, demo):
    with demo.database.transaction() as db:
        db.execute("UPDATE clientes SET nome_completo='Carlos Demo' WHERE id_cliente=1")
    page.reload()
    expect(page.locator('.login-details')).to_contain_text('Carlos Demo')
    page.locator('.tools summary').click()
    page.get_by_role('button', name='Resetar Demo', exact=True).click()
    page.get_by_role('button', name='Confirmar reinício', exact=True).click()
    expect(page.locator('.login-details')).to_contain_text('Carlos Devedor')


def test_ca93_01_pix_hides_logged_in_client_keys(page):
    phone = page.locator('#screen')
    expected = [
        ('Carlos Devedor', ['mariana.demo@example.invalid', 'pedro.demo@example.invalid'], 'carlos.demo@example.invalid'),
        ('Mariana Boa Pagadora', ['carlos.demo@example.invalid', 'pedro.demo@example.invalid'], 'mariana.demo@example.invalid'),
        ('Pedro Poupador', ['carlos.demo@example.invalid', 'mariana.demo@example.invalid'], 'pedro.demo@example.invalid'),
    ]
    for name, options, own_key in expected:
        page.get_by_role('button', name='Trocar', exact=True).click()
        phone.get_by_text(name, exact=True).click()
        enter(page)
        phone.get_by_role('button', name='Pix', exact=True).click()
        expect(phone.locator('select[name="key"] option')).to_have_text(options)
        phone.get_by_role('button', name='Minhas chaves Pix', exact=True).click()
        expect(phone.locator('.phone-body')).to_contain_text(own_key)
        phone.get_by_role('button', name='Voltar', exact=True).click()
        phone.get_by_role('button', name='Voltar', exact=True).click()
        phone.get_by_role('button', name='Sair', exact=True).click()


def test_ca98_01_profile_shows_only_employment_data(page):
    phone = page.locator('#screen')
    cases = [
        ('Carlos Devedor', 'Empregado CLT (Privado)', '4.000,00', 'BANESTES'),
        ('Mariana Boa Pagadora', 'Empregado Público (CLT)', '6.000,00', 'BANESTES'),
        ('Pedro Poupador', 'Servidor Público Estatutário', '8.000,00', 'OUTRO_BANCO'),
    ]
    for name, vinculo, salario, sal_bank in cases:
        page.get_by_role('button', name='Trocar', exact=True).click()
        phone.get_by_text(name, exact=True).click()
        enter(page)
        page.locator('#home-menu').click()
        phone.locator('.menu-row[data-action="profile"]').click()
        expect(phone.locator('.phone-body')).to_contain_text(vinculo)
        expect(phone.locator('.phone-body')).to_contain_text(salario)
        expect(phone.locator('.phone-body')).to_contain_text(sal_bank)
        assert 'Saldo disponível:' not in phone.locator('.phone-body').inner_text()
        assert 'Exercício 2026' not in phone.locator('.phone-body').inner_text()
        expect(seq_http_go(page)).to_have_count(1)
        phone.get_by_role('button', name='Voltar', exact=True).click()
        phone.get_by_role('button', name='Voltar', exact=True).click()
        phone.get_by_role('button', name='Sair', exact=True).click()


def test_ca109_ca110_consent_revocation_and_on_demand_modalities(page):
    phone = page.locator('#screen')
    # 1. Carlos abre Empréstimos: apenas 1 chamada (/modalidades-emprestimo), somente as 2 modalidades implementadas (CHG-62), sem /emprestimos
    enter(page)
    phone.get_by_role('button', name='Empréstimos', exact=True).click()
    expect(phone.locator('.modality-row')).to_have_count(2)
    for idx in range(2):
        expect(phone.locator('.modality-row').nth(idx)).to_be_enabled()
    expect(phone.locator('[data-open-modality="FINANCIAMENTO_VEICULOS_BENS"]')).to_be_visible()
    expect(phone.locator('[data-open-modality="SAQUE_FGTS"]')).to_be_visible()
    expect(phone.locator('[data-open-modality="CONSIGNADO"]')).to_have_count(0)
    expect(phone.locator('[data-open-modality="EMPRESTIMO_CLT"]')).to_have_count(0)
    expect(phone.locator('[data-open-modality="CREDITO_PESSOAL"]')).to_have_count(0)
    expect(phone.locator('[data-open-modality="ANTECIPACAO_CREDITO"]')).to_have_count(0)
    expect(phone.locator('[data-open-modality="CREDITO_IMOBILIARIO"]')).to_have_count(0)
    expect(seq_http_go(page)).to_have_count(1)
    assert '/emprestimos' not in seq_text(page)

    # 2. Clicar em Saque FGTS sem autorização abre modal sem chamar Caixa
    phone.locator('[data-open-modality="SAQUE_FGTS"]').click()
    expect(phone.locator('#consent-modal')).to_be_visible()
    expect(phone.locator('#consent-title')).to_contain_text('Caixa')
    assert '/caixa/' not in seq_text(page)

    # 3. Autorizar consulta -> exibe saldo FGTS e seta externa Caixa no Diagrama
    phone.get_by_role('button', name='Autorizar consulta', exact=True).click()
    expect(phone.locator('#consent-modal')).to_have_count(0)
    expect(phone.locator('.phone-body')).to_contain_text('4.500,00')
    expect(seq_ext_go(page)).to_have_count(1)
    seq_ext_go(page).first.click()
    expect(page.locator('#inspector-dialog')).to_be_visible()
    expect(page.locator('#inspector-content')).to_contain_text('saldos_fgts')
    page.locator('#close-inspector').click()

    # 4. Voltar para Empréstimos -> Meus contratos sob demanda -> voltar para Home
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.locator('[data-action="contracts"]').click()
    expect(seq_http_go(page)).to_have_count(1)
    assert '/emprestimos' in seq_text(page)
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.get_by_role('button', name='Voltar', exact=True).click()

    # 5. Menu -> Autorizações externas -> Revogar Caixa -> Saque FGTS volta a pedir autorização
    page.locator('#home-menu').click()
    phone.locator('.menu-row[data-action="authorizations"]').click()
    expect(phone.locator('.phone-body')).to_contain_text('Consulta de Saldo FGTS')
    phone.locator('[data-revoke="CAIXA_FGTS"]').click()
    expect(phone.locator('.phone-body')).to_contain_text('Nenhuma autorização externa ativa')
    expect(phone.locator('.phone-body')).to_contain_text('Revogada')
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.get_by_role('button', name='Empréstimos', exact=True).click()
    phone.locator('[data-open-modality="SAQUE_FGTS"]').click()
    expect(phone.locator('#consent-modal')).to_be_visible()
    phone.get_by_role('button', name='Agora não', exact=True).click()
    expect(phone.locator('#consent-modal')).to_have_count(0)

    # 6. Trocar para Pedro: Financiamento de Veículos/Bens (interna, sem chamadas externas) abre formulário; Saque FGTS pede autorização Caixa
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.get_by_role('button', name='Sair', exact=True).click()
    page.get_by_role('button', name='Trocar', exact=True).click()
    phone.get_by_text('Pedro Poupador', exact=True).click()
    enter(page)
    phone.get_by_role('button', name='Empréstimos', exact=True).click()
    expect(phone.locator('.modality-row')).to_have_count(2)
    phone.locator('[data-open-modality="FINANCIAMENTO_VEICULOS_BENS"]').click()
    expect(phone.locator('.phone-body')).to_contain_text('Simular financiamento')
    expect(seq_ext_go(page)).to_have_count(0)
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.locator('[data-open-modality="SAQUE_FGTS"]').click()
    expect(phone.locator('#consent-modal')).to_be_visible()
    phone.get_by_role('button', name='Autorizar consulta', exact=True).click()
    expect(phone.locator('.phone-body')).to_contain_text('Sem conta FGTS vinculada')
    expect(seq_ext_go(page)).to_have_count(1)


def test_ca112_ca113_ca114_offer_consent_popup_preferences_and_pix_credit(page):
    phone = page.locator('#screen')
    expect(page.locator('#phone-date')).to_have_text('01/07/2027')

    # 1. Primeiro acesso abre popup seletivo com título "Preferência de Ofertas", 8 opções desmarcadas e 3º bloco causal no Fluxo
    enter(page, dismiss_offers=False)
    modal = phone.locator('#offer-consent-modal')
    expect(modal).to_be_visible()
    expect(modal.locator('#offer-consent-title')).to_have_text('Preferência de Ofertas')
    expect(seq_http_go(page)).to_have_count(3)
    seq_http_go(page).nth(2).click()
    expect(page.locator('#inspector-dialog')).to_be_visible()
    expect(page.locator('#inspector-content')).to_contain_text('2027-07-01')
    expect(page.locator('#inspector-content')).to_contain_text('"pendente_configuracao_inicial": true')
    page.locator('#close-inspector').click()
    boxes = modal.locator('input[name="offer"]')
    expect(boxes).to_have_count(8)
    for i in range(8):
        expect(boxes.nth(i)).not_to_be_checked()
    assert 'marcar todas' not in modal.inner_text().lower()

    # 2. Recusar todas -> exibe aviso com caminho Menu -> Preferências de Ofertas -> não reabre ao relogar
    modal.get_by_role('button', name='Não quero receber ofertas', exact=True).click()
    expect(phone.locator('#offer-saved-modal')).to_be_visible()
    expect(phone.locator('#offer-saved-modal')).to_contain_text('Menu → Preferências de Ofertas')
    phone.get_by_role('button', name='Ir para o início', exact=True).click()
    expect(phone.locator('#offer-saved-modal')).to_have_count(0)

    phone.get_by_role('button', name='Sair', exact=True).click()
    enter(page, dismiss_offers=False)
    expect(phone.locator('#offer-consent-modal')).to_have_count(0)

    # 3. Pix sem CREDITO_NO_PIX mostra apenas Saldo da conta
    phone.get_by_role('button', name='Pix', exact=True).click()
    phone.get_by_role('button', name='Conferir destinatário', exact=True).click()
    expect(phone.locator('[data-pix-credit-option]')).to_have_count(0)
    expect(phone.locator('.pay-option')).to_have_count(1)
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.get_by_role('button', name='Voltar', exact=True).click()

    # 4. Atalho Preferências na Home (linha abaixo de Extrato) -> autorizar CREDITO_NO_PIX -> salvar
    phone.locator('.quick-actions [data-action="preferences"]').click()
    phone.locator('input[name="offer"][value="CREDITO_NO_PIX"]').check()
    phone.get_by_role('button', name='Salvar alterações', exact=True).click()
    expect(phone.locator('.phone-body')).to_contain_text('Carência 24h')
    phone.get_by_role('button', name='Voltar', exact=True).click()

    # 5. Pix com CREDITO_NO_PIX autorizado em 01/07/2027 exibe aviso de carência 24h até 02/07/2027; após Opções -> Avançar +24h libera o cartão
    phone.get_by_role('button', name='Pix', exact=True).click()
    phone.locator('input[name="amount"]').fill('50.00')
    phone.get_by_role('button', name='Conferir destinatário', exact=True).click()
    expect(phone.locator('[data-pix-carencia]')).to_be_visible()
    expect(phone.locator('[data-pix-carencia]')).to_contain_text('02/07/2027')
    expect(phone.locator('[data-pix-credit-option]')).to_have_count(0)

    page.locator('.tools summary').click()
    page.locator('[data-tool="advance-24h"]').click()
    expect(page.locator('#phone-date')).to_have_text('02/07/2027')
    expect(phone.locator('[data-pix-carencia]')).to_have_count(0)
    expect(phone.locator('[data-pix-credit-option]')).to_be_visible()
    phone.locator('input[name="pix_pay"][value="CARTAO_CREDITO"]').check()
    phone.get_by_role('button', name='Sim, confirmar Pix', exact=True).click()
    expect(phone.locator('.phone-body')).to_contain_text('Pix no cartão confirmado')
    expect(phone.locator('.phone-body')).to_contain_text('2.950,00')
    phone.get_by_role('button', name='Voltar ao início', exact=True).click()
    expect(phone.locator('.balance strong')).to_contain_text('1.000,00')

    # 6. Revogar CREDITO_NO_PIX em Preferências -> grava Revogada e opção some do Pix; Reset restaura 01/07/2027
    page.locator('#home-menu').click()
    phone.locator('.menu-row[data-action="preferences"]').click()
    phone.locator('input[name="offer"][value="CREDITO_NO_PIX"]').uncheck()
    phone.get_by_role('button', name='Salvar alterações', exact=True).click()
    expect(phone.locator('.phone-body')).to_contain_text('Revogada')
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.get_by_role('button', name='Pix', exact=True).click()
    phone.get_by_role('button', name='Conferir destinatário', exact=True).click()
    expect(phone.locator('[data-pix-credit-option]')).to_have_count(0)
    page.locator('.tools summary').click()
    page.locator('[data-tool="reset"]').click()
    expect(page.locator('#tool-dialog')).to_have_class('is-compact')
    assert page.locator('#tool-dialog').bounding_box()['width'] <= 421
    page.locator('[data-reset]').click()
    expect(page.locator('#phone-date')).to_have_text('01/07/2027')


def test_ca126_ca129_self_service_painel_dividas_connect_filters_and_charts(page):
    phone = page.locator('#screen')
    enter(page)
    # CA168-01: Home limpa sem o aviso de ambiente demonstrativo
    assert 'Ambiente demonstrativo' not in phone.inner_text()

    # 1. Abrir Painel de Dívidas sem consentimentos externos -> apenas 1 endpoint (CORE_BANESTES) e sem jargão técnico na tela do cliente
    phone.locator('.debt-banner').click()
    expect(phone.locator('.phone-heading h2')).to_have_text('Painel de Dívidas')
    expect(seq_http_go(page)).to_have_count(1)
    panel_text = phone.inner_text()
    for jargon in ('Pipeline Medallion', 'Bronze', 'Silver', 'Gold', 'Retenção 5 anos', '(Core)'):
        assert jargon not in panel_text
    expect(phone.locator('[data-connect-source="OPEN_FINANCE"]')).to_be_visible()
    expect(phone.locator('[data-connect-source="SCR"]')).to_be_visible()

    # 2. Conectar Open Finance sob demanda -> modal amigável + seta externa Open Finance no Diagrama
    phone.locator('[data-connect-source="OPEN_FINANCE"]').click()
    expect(phone.locator('#consent-modal')).to_be_visible()
    modal_of_text = phone.locator('#consent-modal').inner_text()
    assert 'TERMO_OPEN_FINANCE_V1' not in modal_of_text and 'data/hora UTC' not in modal_of_text and 'retenção de 5 anos' not in modal_of_text
    assert 'Menu → Autorizações externas' in modal_of_text
    phone.get_by_role('button', name='Autorizar consulta', exact=True).click()
    expect(phone.locator('#consent-modal')).to_have_count(0)
    expect(seq_ext_go(page)).to_have_count(1)
    assert 'open-finance' in seq_text(page)

    # 3. Conectar SCR sob demanda -> 2 setas externas + 50,00% + alerta 40% + Medallion preservado no modal
    phone.locator('[data-connect-source="SCR"]').click()
    expect(phone.locator('#consent-modal')).to_be_visible()
    modal_scr_text = phone.locator('#consent-modal').inner_text()
    assert 'TERMO_SCR_BACEN_V1' not in modal_scr_text and 'data/hora UTC' not in modal_scr_text and 'retenção de 5 anos' not in modal_scr_text
    phone.get_by_role('button', name='Autorizar consulta', exact=True).click()
    expect(seq_ext_go(page)).to_have_count(2)
    expect(phone.locator('.phone-body')).to_contain_text('50,00%')
    expect(phone.locator('.phone-body')).to_contain_text('Res. BCB 601, Art. 7º, IV')
    page.locator('#seq-svg .seq-step[data-step-kind="req"][data-endpoint*="painel-dividas"]').first.click()
    expect(page.locator('#inspector-content')).to_contain_text('"duplicatas_removidas": 1')
    expect(page.locator('#inspector-content')).to_contain_text('BCB_5_ANOS_IMUTAVEL')
    expect(page.locator('#inspector-content')).to_contain_text('semantic_painel_dividas')
    page.locator('#close-inspector').click()

    # 4. Detalhamento e filtros por Instituição e Modalidade
    phone.locator('[data-action="debt-details"]').click()
    expect(phone.locator('.contract-item')).to_have_count(5)
    expect(phone.locator('.phone-body')).to_contain_text('Cheque especial')
    expect(phone.locator('.phone-body')).to_contain_text('Consolidado (Open Finance + SCR)')
    # CA168-01: selo Consolidado 100% contido no card pai e sem sobrepor o parágrafo irmão
    badge_card = phone.locator('.contract-item:has(.badge-new)').first
    card_box = badge_card.bounding_box()
    badge_box = badge_card.locator('.badge-new').bounding_box()
    para_box = badge_card.locator('p').first.bounding_box()
    assert card_box and badge_box and para_box
    assert badge_box['y'] >= card_box['y'] and badge_box['y'] + badge_box['height'] <= card_box['y'] + card_box['height'] + 1
    assert badge_box['x'] + badge_box['width'] <= card_box['x'] + card_box['width'] + 1
    assert badge_box['y'] + badge_box['height'] <= para_box['y'] + 1
    phone.locator('select[name="debt_filter_inst"]').select_option('SICOOB')
    expect(phone.locator('.contract-item')).to_have_count(3)
    phone.locator('select[name="debt_filter_mod"]').select_option('CHEQUE_ESPECIAL')
    expect(phone.locator('.contract-item')).to_have_count(1)
    phone.get_by_role('button', name='Voltar', exact=True).click()

    # 5. Gráficos de evolução sob demanda (1 endpoint + 2 canvas Chart.js ativos)
    phone.locator('[data-action="debt-charts"]').click()
    expect(seq_http_go(page)).to_have_count(1)
    assert '/evolucao' in seq_text(page)
    expect(phone.locator('#debt-total-chart')).to_be_visible()
    expect(phone.locator('#debt-pct-chart')).to_be_visible()
    assert page.evaluate('debtChartsInstances.length') == 2
    phone.get_by_role('button', name='Voltar', exact=True).click()

    # 6. Simulador de custos e comprometimento no Painel (Art. 5º-7º): gráfico futuro, alerta 40% e ciência formal
    phone.locator('[data-action="debt-simulator"]').click()
    expect(phone.locator('.phone-heading h2')).to_have_text('Simular crédito')
    phone.locator('select[name="modality"]').select_option('CREDITO_PESSOAL')
    phone.locator('input[name="amount"]').fill('5000.00')
    phone.locator('input[name="installments"]').fill('12')
    phone.get_by_role('button', name='Simular custos e impacto', exact=True).click()
    expect(seq_http_go(page)).to_have_count(1)
    assert '/simular' in seq_text(page)
    expect(phone.locator('.phone-body')).to_contain_text('Resultado da simulação')
    expect(phone.locator('.phone-body')).to_contain_text('40%')
    expect(phone.locator('#sim-future-chart')).to_be_visible()
    assert page.evaluate('debtChartsInstances.length') == 1
    sim_text = phone.inner_text()
    for jargon in ('Pipeline Medallion', 'Bronze', 'Silver', 'Gold', 'data/hora UTC'):
        assert jargon not in sim_text
    phone.locator('input[name="debt_sim_ack"]').check()
    expect(phone.locator('.phone-body')).to_contain_text('Ciência formal confirmada')


def test_ca138_saque_fgts_end_to_end_browser(page):
    phone = page.locator('#screen')
    enter(page)

    # 1. Empréstimos -> Saque FGTS -> autorizar Caixa -> simular 1.000 em 2 anos
    phone.get_by_role('button', name='Empréstimos', exact=True).click()
    phone.locator('[data-open-modality="SAQUE_FGTS"]').click()
    expect(phone.locator('#consent-modal')).to_be_visible()
    phone.get_by_role('button', name='Autorizar consulta', exact=True).click()
    expect(phone.locator('.phone-body')).to_contain_text('4.500,00')

    phone.locator('form[data-form="fgts-sim"] input[name="amount"]').fill('1000.00')
    phone.locator('form[data-form="fgts-sim"] select[name="years"]').select_option('2')
    phone.get_by_role('button', name='Simular Saque FGTS', exact=True).click()
    expect(phone.locator('.phone-body')).to_contain_text('Simulação Saque FGTS')
    expect(phone.locator('[data-action="contract-fgts"]')).to_be_disabled()
    expect(seq_http_go(page)).to_have_count(4)
    expect(seq_ext_go(page)).to_have_count(1)

    # 2. Marcar ciência formal e contratar -> exibe bloqueio Caixa, novo saldo 2.000,00 e 2 setas externas Caixa
    phone.locator('input[name="fgts_ack"]').check()
    expect(phone.locator('[data-action="contract-fgts"]')).to_be_enabled()
    phone.locator('[data-action="contract-fgts"]').click()
    expect(phone.locator('.phone-heading h2')).to_have_text('Saque FGTS contratado')
    expect(phone.locator('.phone-body')).to_contain_text('2.000,00')
    expect(phone.locator('.phone-body')).to_contain_text('Bloqueio confirmado na Caixa')
    expect(seq_http_go(page)).to_have_count(5)
    assert '/caixa/v1/fgts/1/bloquear' in seq_text(page)

    # 3. Visualizar parcelas (2 parcelas anuais) -> voltar ao início -> Meus contratos exibe "Saque FGTS"
    phone.get_by_role('button', name='Visualizar parcelas', exact=True).click()
    expect(phone.locator('.phone-body .contract-item')).to_have_count(2)
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.get_by_role('button', name='Voltar ao início', exact=True).click()
    expect(phone.locator('.balance strong')).to_contain_text('2.000,00')
    phone.get_by_role('button', name='Empréstimos', exact=True).click()
    phone.locator('[data-action="contracts"]').click()
    expect(phone.locator('.phone-body')).to_contain_text('Saque FGTS #')


def test_ca153_offer_dispatch_orchestrator_bell_and_audit_log(page):
    phone = page.locator('#screen')
    enter(page)

    # 1. Disparar Crédito Pessoal para Carlos (vulnerável) -> 4 endpoints no Diagrama, oferta SUPRIMIDA e sino sem badge
    page.locator('[data-dispatch-offer="CREDITO_PESSOAL"]').click()
    expect(seq_http_go(page)).to_have_count(4)
    assert 'suitability' in seq_text(page)
    expect(phone.locator('[data-bell-badge]')).to_have_count(0)

    # 2. Disparar Renegociação (sem dinheiro novo) para Carlos -> PERMITIR, sino acende com badge 1 e abre tela Notificações amigável
    page.locator('[data-dispatch-offer="RENEGOCIACAO_SEM_DINHEIRO_NOVO"]').click()
    expect(seq_http_go(page)).to_have_count(4)
    expect(phone.locator('[data-bell-badge]')).to_have_text('1')
    phone.locator('[data-action="notifications"]').click()
    expect(phone.locator('.phone-heading h2')).to_have_text('Notificações')
    expect(phone.locator('.phone-body')).to_contain_text('Renegociação (sem dinheiro novo)')

    # 3. Opções -> Log de Ofertas (5 anos) exibe tanto SUPRIMIR quanto PERMITIR
    page.locator('.tools summary').click()
    page.locator('[data-tool="offer-audit"]').click()
    expect(page.locator('#tool-dialog')).to_be_visible()
    expect(page.locator('#dialog-content')).to_contain_text('SUPRIMIR')
    expect(page.locator('#dialog-content')).to_contain_text('PERMITIR')
    expect(page.locator('#dialog-content')).to_contain_text('BCB_5_ANOS_IMUTAVEL')


def test_ca156_pix_credit_refund_browser_and_spi_external_card(page):
    phone = page.locator('#screen')
    enter(page, dismiss_offers=False)
    modal = phone.locator('#offer-consent-modal')
    expect(modal).to_be_visible()
    modal.locator('input[name="offer"][value="CREDITO_NO_PIX"]').check()
    modal.get_by_role('button', name='Salvar preferências', exact=True).click()
    phone.get_by_role('button', name='Ir para o início', exact=True).click()

    # Avançar +24h para liberar Pix no cartão
    page.locator('.tools summary').click()
    page.locator('[data-tool="advance-24h"]').click()
    expect(page.locator('#phone-date')).to_have_text('02/07/2027')

    # Fazer Pix no cartão de R$ 50,00
    phone.get_by_role('button', name='Pix', exact=True).click()
    phone.locator('input[name="amount"]').fill('50.00')
    phone.get_by_role('button', name='Conferir destinatário', exact=True).click()
    # CA167-01: radios de Saldo da conta e Cartão de crédito devem ter tamanho padrão (<= 20x20px)
    radios = phone.locator('input[name="pix_pay"]')
    expect(radios).to_have_count(2)
    for idx in range(2):
        box = radios.nth(idx).bounding_box()
        assert box is not None and box['width'] <= 20 and box['height'] <= 20, f'Radio {idx} gigante: {box}'
    phone.locator('input[name="pix_pay"][value="CARTAO_CREDITO"]').check()
    phone.get_by_role('button', name='Sim, confirmar Pix', exact=True).click()
    expect(phone.locator('.phone-body')).to_contain_text('2.950,00')
    phone.get_by_role('button', name='Voltar ao início', exact=True).click()

    # Abrir Pix -> Meus Pix no cartão -> Solicitar devolução (estorno) -> card externo SPI · Bacen + limite 3.000,00
    phone.get_by_role('button', name='Pix', exact=True).click()
    phone.get_by_role('button', name='Meus Pix no cartão', exact=True).click()
    expect(phone.locator('.phone-heading h2')).to_have_text('Meus Pix no cartão')
    phone.locator('[data-refund-pix]').click()
    expect(phone.locator('.phone-body')).to_contain_text('Estornado (total)')
    expect(seq_ext_go(page)).to_have_count(1)
    assert 'spi/v1/pix/devolucoes' in seq_text(page)
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.get_by_role('button', name='Cartões', exact=True).click()
    expect(phone.locator('.phone-body')).to_contain_text('3.000,00')


def test_ca160_financiamento_veiculos_end_to_end_browser(page):
    phone = page.locator('#screen')
    # Trocar para Mariana Boa Pagadora e entrar
    phone.get_by_role('button', name='Trocar', exact=True).click()
    phone.get_by_role('button', name='Mariana Boa Pagadora').click()
    enter(page)

    # Empréstimos -> Financiamento de Veículos/Bens -> simular 30.000 com entrada 6.000 em 48x
    phone.get_by_role('button', name='Empréstimos', exact=True).click()
    phone.locator('[data-open-modality="FINANCIAMENTO_VEICULOS_BENS"]').click()
    phone.locator('form[data-form="veic-sim"] input[name="bem"]').fill('30000.00')
    phone.locator('form[data-form="veic-sim"] input[name="entrada"]').fill('6000.00')
    phone.locator('form[data-form="veic-sim"] input[name="installments"]').fill('48')
    phone.get_by_role('button', name='Simular financiamento', exact=True).click()
    expect(phone.locator('.phone-body')).to_contain_text('24.000,00')
    expect(seq_http_go(page)).to_have_count(2)
    assert '/painel-dividas/2/simular' in seq_text(page)
    expect(phone.locator('[data-action="contract-veic"]')).to_be_disabled()

    # Marcar ciência formal e contratar -> 48 parcelas e contrato listado em Meus contratos
    phone.locator('input[name="veic_ack"]').check()
    expect(phone.locator('[data-action="contract-veic"]')).to_be_enabled()
    phone.locator('[data-action="contract-veic"]').click()
    expect(phone.locator('.phone-heading h2')).to_have_text('Financiamento contratado')
    expect(phone.locator('.phone-body')).to_contain_text('26.000,00')
    phone.get_by_role('button', name='Visualizar parcelas', exact=True).click()
    expect(phone.locator('.phone-body .contract-item')).to_have_count(48)
    phone.get_by_role('button', name='Voltar', exact=True).click()
    phone.get_by_role('button', name='Voltar ao início', exact=True).click()
    phone.get_by_role('button', name='Empréstimos', exact=True).click()
    phone.locator('[data-action="contracts"]').click()
    expect(phone.locator('.phone-body')).to_contain_text('Financiamento de Veículos/Bens #')


def test_ca164_renegociacao_button_contained_in_simulator_card(page):
    for width, height in ((1280, 720), (1366, 768), (1440, 900), (1920, 1080), (390, 844)):
        page.set_viewport_size({'width': width, 'height': height})
        sim_box = page.locator('.simulator').bounding_box()
        btn_box = page.locator('.offer-controls button.is-reneg').bounding_box()
        assert sim_box is not None and btn_box is not None
        assert btn_box['y'] + btn_box['height'] <= sim_box['y'] + sim_box['height'] + 1, f'Overflow vertical em {width}x{height}'
        assert btn_box['x'] + btn_box['width'] <= sim_box['x'] + sim_box['width'] + 1, f'Overflow horizontal em {width}x{height}'
        assert page.locator('body').evaluate('(e)=>e.scrollWidth') <= width + 1


def test_ca171_ca173_web_simulator_360_view_and_flow_json_popup(page):
    # CA171-01 + CHG-69: Padrão inicial é Mobile (smartphone + Diagrama visíveis; Agência Web oculto; sem Fluxo/Raio-X antigos)
    expect(page.locator('.simulator')).to_be_visible()
    expect(page.locator('#diagram-panel')).to_be_visible()
    expect(page.locator('#flow')).to_have_count(0)
    expect(page.locator('.xray')).to_have_count(0)
    expect(page.locator('#web-simulator')).to_be_hidden()

    # Trocar para Agência Web -> esquerda exibe tela de seleção de cliente; direita mantém Diagrama
    page.locator('#mode-web').click()
    web = page.locator('#web-simulator')
    expect(web).to_be_visible()
    expect(page.locator('#diagram-panel')).to_be_visible()
    expect(page.locator('.simulator')).to_be_hidden()

    # CA174-01: Tela de seleção prévia exibe os 3 clientes e não exibe cards 360º nem chamadas de painel ainda
    expect(web).to_contain_text('Selecione um cliente para iniciar o atendimento')
    expect(web.locator('.web-select-card')).to_have_count(3)
    expect(web.locator('.web-kpi-strip')).to_have_count(0)
    assert '/painel-dividas/' not in seq_text(page)

    # Selecionar Carlos Devedor -> dispara as 6 APIs reais e abre a visão 360º
    web.locator('[data-web-client="1"]').click()
    expect(web).to_contain_text('Carlos Devedor')
    expect(web).to_contain_text('Empregado CLT (Privado)')
    expect(web).to_contain_text('Open Finance (Bacen)')
    expect(web).to_contain_text('SCR (Banco Central)')
    expect(web).to_contain_text('Não autorizado')
    expect(seq_http_go(page)).to_have_count(6)
    assert '/painel-dividas/1' in seq_text(page)

    # CA173-01 / CA181-01: Clicar em qualquer seta no Diagrama abre o popup modal com JSON + tabelas
    seq_http_go(page).first.click()
    dialog = page.locator('#inspector-dialog')
    expect(dialog).to_be_visible()
    expect(page.locator('#inspector-content')).to_contain_text('"dados"')
    expect(page.locator('#inspector-content')).to_contain_text('Tabelas acessadas no Banco')
    expect(page.locator('#inspector-content .sql-ops-list')).to_have_count(0)
    page.locator('#close-inspector').click()
    expect(dialog).to_be_hidden()

    # Voltar à seleção via "← Trocar cliente" e abrir Mariana Boa Pagadora (CLT Público, R$ 2.000,00)
    web.locator('[data-web-back]').click()
    expect(web.locator('.web-select-card')).to_have_count(3)
    web.locator('[data-web-client="2"]').click()
    expect(web).to_contain_text('Mariana Boa Pagadora')
    expect(web).to_contain_text('Empregado Público (CLT)')
    expect(web).to_contain_text('2.000,00')

    # Testar oferta assistida na agência (canal AGENCIA) e consulta sob demanda de cartões
    web.locator('[data-web-load="cards"]').click()
    expect(web).to_contain_text('Cartões de Crédito')
    web.locator('[data-web-offer="RENEGOCIACAO_SEM_DINHEIRO_NOVO"]').click()
    expect(web).to_contain_text('Canal AGENCIA')
    expect(web).to_contain_text('PERMITIR')

    # Voltar para Mobile restaura smartphone ao lado do Diagrama
    page.locator('#mode-mobile').click()
    expect(page.locator('.simulator')).to_be_visible()
    expect(page.locator('#diagram-panel')).to_be_visible()
    expect(page.locator('#web-simulator')).to_be_hidden()


def test_ca180_ca181_diagram_tabs_roundtrip_and_sql_json_modal(page):
    # CA180-01: Sem Fluxo/Raio-X antigos; Diagrama com abas Sequência ao vivo + Mapa completo
    expect(page.locator('#flow')).to_have_count(0)
    expect(page.locator('.xray')).to_have_count(0)
    expect(page.locator('#diagram-panel')).to_be_visible()
    expect(page.locator('#tab-seq')).to_have_attribute('aria-selected', 'true')
    expect(page.locator('#tab-map')).to_have_attribute('aria-selected', 'false')

    # Entrar no app -> Sequência ao vivo exibe somente chamadas de API (ida) e retornos HTTP (volta), sem legendas (CA183-01)
    expect(page.locator('.diagram-legend')).to_have_count(0)
    enter(page)
    expect(page.locator('#seq-svg .seq-step[data-direction="go"][data-step-kind="req"]')).to_have_count(3)
    expect(page.locator('#seq-svg .seq-step[data-step-kind="sql-r"]')).to_have_count(0)
    expect(page.locator('#seq-svg .seq-step[data-step-kind="sql-w"]')).to_have_count(0)
    expect(page.locator('#seq-svg .seq-step[data-direction="back"][data-step-kind="ret-ok"]')).to_have_count(3)
    expect(page.locator('#seq-svg .seq-step')).to_have_count(6)
    expect(page.locator('#diagram-metrics')).to_contain_text('3 endpoints')
    assert 'SQL' not in page.locator('#diagram-metrics').inner_text()
    seq_visible = page.locator('#sequence-canvas').inner_text()
    for forbidden in ('SELECT', 'INSERT', 'UPDATE', 'DELETE', 'Banco SQLite'):
        assert forbidden not in seq_visible

    # CA181-01 + CA182-01: Clicar em uma seta da sequência abre modal com tabelas acessadas + Request/Response JSON, sem lista de queries SQL
    page.locator('#seq-svg .seq-step[data-step-kind="req"]').first.click()
    expect(page.locator('#inspector-dialog')).to_be_visible()
    expect(page.locator('#inspector-title')).to_contain_text('POST /api/v1/sessao/entrar')
    expect(page.locator('#inspector-content')).to_contain_text('Tabelas acessadas no Banco')
    expect(page.locator('#inspector-content')).to_contain_text('contas')
    expect(page.locator('#inspector-content .sql-ops-list')).to_have_count(0)
    assert 'SELECT ' not in page.locator('#inspector-content').inner_text()
    expect(page.locator('#inspector-content')).to_contain_text('Request (JSON enviado)')
    expect(page.locator('#inspector-content')).to_contain_text('Response (JSON retornado)')
    page.locator('#close-inspector').click()

    # Alternar para Mapa completo -> exibe todos os endpoints e as 24 tabelas (sem tipos_contas) com destaque ao vivo + curvas SVG de ida e volta
    page.locator('#tab-map').click()
    expect(page.locator('#diagram-map-view')).to_be_visible()
    expect(page.locator('[data-map-table]')).to_have_count(24)
    expect(page.locator('[data-map-table="tipos_contas"]')).to_have_count(0)
    expect(page.locator('[data-map-endpoint].is-hit')).to_have_count(3)
    expect(page.locator('#map-edges-svg .map-edge-go.is-active')).not_to_have_count(0)
    expect(page.locator('#map-edges-svg .map-edge-ret')).not_to_have_count(0)

    # Clicar em endpoint já executado no Mapa abre modal com JSON + SQL
    page.locator('[data-map-endpoint="POST /api/v1/sessao/entrar"]').click()
    expect(page.locator('#inspector-dialog')).to_be_visible()
    expect(page.locator('#inspector-content')).to_contain_text('Response (JSON retornado)')
    page.locator('#close-inspector').click()

    # Clicar em endpoint não executado no Mapa abre modal arquitetural com tabelas mapeadas
    page.locator('[data-map-endpoint="POST /api/v1/pix/devolucoes"]').click()
    expect(page.locator('#inspector-dialog')).to_be_visible()
    expect(page.locator('#inspector-content')).to_contain_text('operacoes_pix_credito')
    page.locator('#close-inspector').click()
