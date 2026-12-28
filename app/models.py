"""Contratos pequenos da base demonstrativa; valores em reais, sem float."""
from decimal import Decimal
from typing import Annotated, Any, Literal
from pydantic import BaseModel, ConfigDict, Field, StrictBool, model_validator

Id = Annotated[int, Field(gt=0, le=2147483647)]
StrictId = Annotated[int, Field(strict=True, gt=0, le=2147483647)]
Money = Annotated[str, Field(pattern=r'^(0|[1-9][0-9]{0,12})\.[0-9]{2}$')]
MAX_MONEY = 999999999999999


class Input(BaseModel):
    model_config = ConfigDict(extra='forbid')


class Enter(Input):
    id_cliente: StrictId
    id_conta: StrictId | None = None


class PixLookup(Input):
    chave_pix: Annotated[str, Field(min_length=1, max_length=150)]


class PixTransfer(Input):
    id_conta_origem: StrictId
    chave_pix_destino: Annotated[str, Field(min_length=1, max_length=150)]
    id_conta_destino_confirmada: StrictId
    valor: Money
    confirmo_destinatario: StrictBool
    forma_pagamento: Literal['SALDO_CONTA', 'CARTAO_CREDITO'] = 'SALDO_CONTA'
    id_cartao: StrictId | None = None

    @model_validator(mode='after')
    def confirmed(self):
        if not self.confirmo_destinatario:raise ValueError('Confirme o destinatário.')
        return self


OfferType = Literal[
    'CONSIGNADO',
    'EMPRESTIMO_CLT',
    'CREDITO_PESSOAL',
    'ANTECIPACAO_CREDITO',
    'CREDITO_IMOBILIARIO',
    'FINANCIAMENTO_VEICULOS_BENS',
    'SAQUE_FGTS',
    'CREDITO_NO_PIX',
]


class OfferChoice(Input):
    tipo_oferta: OfferType
    autorizada: StrictBool


class OfferPreferencesInput(Input):
    escolhas: Annotated[list[OfferChoice], Field(min_length=1, max_length=8)]

    @model_validator(mode='after')
    def unique_types(self):
        codes = [item.tipo_oferta for item in self.escolhas]
        if len(codes) != len(set(codes)):
            raise ValueError('Não repita a mesma modalidade de oferta na requisição.')
        return self


class Reset(Input):
    confirmar: StrictBool


class AdvanceClockInput(Input):
    horas: Annotated[int, Field(strict=True, ge=1, le=720)] = 24


class ExternalAuthorizationInput(Input):
    servico_externo: Literal['CAIXA_FGTS', 'RECEITA_IRPF', 'OPEN_FINANCE', 'SCR']


ModalityCode = Literal[
    'CONSIGNADO',
    'EMPRESTIMO_CLT',
    'CREDITO_PESSOAL',
    'ANTECIPACAO_CREDITO',
    'CREDITO_IMOBILIARIO',
    'FINANCIAMENTO_VEICULOS_BENS',
    'SAQUE_FGTS',
]


class PainelSimulationInput(Input):
    codigo_modalidade: ModalityCode
    valor_solicitado: Money
    quantidade_parcelas: Annotated[int, Field(strict=True, ge=1, le=360)]
    consumidor: Annotated[str, Field(min_length=2, max_length=40)] = 'APP_PF_BANESTES'


class CaixaFgtsBlockInput(Input):
    valor_bloqueio: Money


class SaqueFgtsSimulateInput(Input):
    valor_solicitado: Money
    quantidade_parcelas: Annotated[int, Field(strict=True, ge=1, le=3)]


class SaqueFgtsContractInput(Input):
    id_conta_destino: StrictId
    valor_solicitado: Money
    quantidade_parcelas: Annotated[int, Field(strict=True, ge=1, le=3)]
    ciente_condicoes: StrictBool

    @model_validator(mode='after')
    def acknowledged(self):
        if not self.ciente_condicoes:
            raise ValueError('Confirme a ciência das condições antes de contratar.')
        return self


DispatchOfferType = Literal[
    'CONSIGNADO',
    'EMPRESTIMO_CLT',
    'CREDITO_PESSOAL',
    'ANTECIPACAO_CREDITO',
    'CREDITO_IMOBILIARIO',
    'FINANCIAMENTO_VEICULOS_BENS',
    'SAQUE_FGTS',
    'RENEGOCIACAO_SEM_DINHEIRO_NOVO',
]


class SuitabilityInput(Input):
    tipo_oferta: DispatchOfferType
    valor_dinheiro_novo: Money = '0.00'
    flag_vulnerabilidade: Literal['BAIXA', 'MODERADA', 'ALTA'] = 'BAIXA'
    possui_atraso: StrictBool = False
    comprometimento_pct: Annotated[str, Field(pattern=r'^(0|[1-9][0-9]{0,3})\.[0-9]{2}$')] = '0.00'


class OfferDispatchInput(Input):
    id_cliente: StrictId
    tipo_oferta: DispatchOfferType
    valor_dinheiro_novo: Money = '0.00'
    canal: Literal['APP_BANESTES', 'PUSH_APP', 'NOVO_IB', 'AGENCIA'] = 'APP_BANESTES'


PixRefundReason = Literal['DEVOLUCAO_VOLUNTARIA', 'MED_FRAUDE', 'FALHA_OPERACIONAL']


class SpiPixRefundInput(Input):
    codigo_e2e_pix: Annotated[str, Field(min_length=8, max_length=80)]
    valor: Money
    motivo: PixRefundReason = 'DEVOLUCAO_VOLUNTARIA'


class PixCreditRefundInput(Input):
    codigo_e2e_pix: Annotated[str, Field(min_length=8, max_length=80)]
    valor: Money | None = None
    motivo: PixRefundReason = 'DEVOLUCAO_VOLUNTARIA'


class Meta(BaseModel):
    correlation_id: str
    call_id: str
    parent_call_id: str | None
    duracao_ms: int
    origem_api: str = 'INTERNA'
    entidade_externa: str | None = None


class Error(BaseModel):
    codigo: str
    mensagem: str


class Envelope(BaseModel):
    dados: dict[str, Any] | None
    erro: Error | None
    meta: Meta


def cents(value):
    return int(Decimal(value) * 100)


def reais(value):
    return format(Decimal(value) / 100, '.2f')
