 'use strict';
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],assets=window.DEMO_ASSETS;
const state={session:crypto.randomUUID(),viewMode:'mobile',client:1,account:null,clients:[],accounts:[],person:{id_cliente:1,nome_completo:'Carlos Devedor'},screen:'login',stack:[],lastBanestes:'login',history:[],historyKeys:new Map(),flowMode:'LOCAL',events:[],activeCorrelation:null,busy:false,hiddenBalance:false,items:[],query:null,result:null,diagram:{tab:'sequence',topology:null,domain:'TODOS',search:'',onlyActive:false,selectedEndpoint:null,selectedTable:null},web:{view:'select',loading:false,clientId:null,person:null,prof:null,accounts:[],painel:null,auths:null,prefs:null,subtab:null,cards:null,loans:null,pixCredits:null,simResult:null,offerResult:null}};
const pixCatalog=[{client:1,key:'carlos.demo@example.invalid'},{client:2,key:'mariana.demo@example.invalid'},{client:3,key:'pedro.demo@example.invalid'}];
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const money=n=>new Intl.NumberFormat('pt-BR',{style:'currency',currency:'BRL'}).format(n??0);
const uuid=()=>crypto.randomUUID();
const account=()=>state.accounts.find(a=>a.id_conta===state.account)||state.selectedAccount||null;
const initials=(person=state.person)=>person.nome_completo.split(' ').slice(0,2).map(n=>n[0]).join('');
const bankDate=iso=>esc(iso.slice(0,10).split('-').reverse().join('/'));
function syncPhoneDate(isoDate){
 if(!isoDate)return;
 state.demoDate=isoDate;
 const el=$('#phone-date');
 if(el)el.textContent=isoDate.slice(0,10).split('-').reverse().join('/');
}
function loanBadge(status){
 const labels={INADIMPLENTE:'Em atraso',QUITADO:'Quitado',APROVADO:'Aprovado',SOLICITADO:'Solicitado',ATRASADA:'Atrasada',PAGA:'Paga',PENDENTE:'Pendente'};
 return `<span class="loan-status" data-status="${esc(status)}">${esc(labels[status]||status)}</span>`;
}
const vinculoLabels={CLT_PRIVADO:'Empregado CLT (Privado)',CLT_PUBLICO:'Empregado Público (CLT)',SERVIDOR_ESTATUTARIO:'Servidor Público Estatutário',APOSENTADO_INSS:'Aposentado / Pensionista INSS',AUTONOMO:'Autônomo / Profissional Liberal'};
const externalTerms={
 CAIXA_FGTS:{entidade:'Caixa',titulo:'Autorizar consulta à Caixa (FGTS)',versao:'TERMO_CAIXA_FGTS_V1',finalidade:'Autorizo o Banestes a consultar meu saldo disponível do FGTS e adesão ao Saque-Aniversário junto à Caixa para avaliar elegibilidade ao Saque FGTS.'},
 RECEITA_IRPF:{entidade:'Receita Federal',titulo:'Autorizar consulta à Receita Federal',versao:'TERMO_RECEITA_IRPF_V1',finalidade:'Autorizo o Banestes a consultar a situação e o valor da minha restituição de Imposto de Renda junto à Receita Federal para avaliar elegibilidade à Antecipação de Crédito.'},
 OPEN_FINANCE:{entidade:'Open Finance · Bacen',titulo:'Autorizar compartilhamento Open Finance',versao:'TERMO_OPEN_FINANCE_V1',finalidade:'Autorizo o Banestes a consultar minhas obrigações financeiras via Open Finance para composição do Painel de Dívidas.'},
 SCR:{entidade:'SCR · Bacen',titulo:'Autorizar consulta ao SCR (Banco Central)',versao:'TERMO_SCR_BACEN_V1',finalidade:'Autorizo o Banestes a consultar minha carteira de crédito no Sistema de Informações de Crédito (SCR) do Banco Central.'}
};
const modalityExternalService={SAQUE_FGTS:'CAIXA_FGTS',ANTECIPACAO_CREDITO:'RECEITA_IRPF'};
const offerCatalog=[
 {tipo_oferta:'CONSIGNADO',nome:'Consignado',norma_referencia:'BCB_602'},
 {tipo_oferta:'EMPRESTIMO_CLT',nome:'Empréstimo CLT',norma_referencia:'BCB_602'},
 {tipo_oferta:'CREDITO_PESSOAL',nome:'Crédito Pessoal',norma_referencia:'BCB_602'},
 {tipo_oferta:'ANTECIPACAO_CREDITO',nome:'Antecipação de Crédito',norma_referencia:'BCB_602'},
 {tipo_oferta:'CREDITO_IMOBILIARIO',nome:'Crédito Imobiliário',norma_referencia:'BCB_602'},
 {tipo_oferta:'FINANCIAMENTO_VEICULOS_BENS',nome:'Financiamento de Veículos/Bens',norma_referencia:'BCB_602'},
 {tipo_oferta:'SAQUE_FGTS',nome:'Saque FGTS',norma_referencia:'BCB_602'},
 {tipo_oferta:'CREDITO_NO_PIX',nome:'Ofertas de crédito no Pix (Cartão de crédito)',norma_referencia:'BCB_603'}
];
const offerStatusLabels={AUTORIZADA:'Autorizada',RECUSADA:'Recusada',REVOGADA:'Revogada',NAO_CONFIGURADA:'Não configurada'};
const modalityNameMap=Object.fromEntries(offerCatalog.filter(o=>o.norma_referencia==='BCB_602').map(o=>[o.tipo_oferta,o.nome]));
const obligationTypeLabels={OPERACAO_CREDITO:'Operação de crédito',CARTAO_POS_PAGO:'Cartão pós-pago',CHEQUE_ESPECIAL:'Cheque especial',OUTROS_CREDITOS:'Outros créditos'};
const criterioLabels={ULTIMO_DIA_MES_ANTERIOR:'Último dia do mês anterior',OPEN_FINANCE_DATA_APRESENTACAO:'Data de hoje (Open Finance)'};
let debtChartsInstances=[];
function destroyDebtCharts(){for(const c of debtChartsInstances){try{c.destroy();}catch{}}debtChartsInstances=[];}
function selectClient(person){
 Object.assign(state,{client:person.id_cliente,person,account:null,selectedAccount:null,accounts:[],stack:[],
   loans:[],modalities:[],modalityDetail:null,authorizations:null,pendingConsent:null,
   offerConsentModal:false,offerSavedNotice:false,accountsModal:false,offerPrefs:null,pixPaymentMethod:'SALDO_CONTA',
   debtPanel:null,debtEvolution:null,debtFilterInst:'',debtFilterMod:'',
   debtSimResult:null,debtSimForm:{codigo_modalidade:'CREDITO_PESSOAL',valor_solicitado:'5000.00',quantidade_parcelas:12},debtSimAck:false,
   fgtsSim:null,fgtsForm:{valor_solicitado:'1000.00',quantidade_parcelas:2},fgtsAck:false,fgtsContract:null,
   veicSim:null,veicForm:{valor_bem:'30000.00',valor_entrada:'6000.00',quantidade_parcelas:48},veicAck:false,veicContract:null,
   notifications:[],unreadNotifications:0,pixCredits:[],
   parcels:[],cards:[],keys:[],statement:null,profile:null,query:null,result:null,hiddenBalance:false});
 go('login',false);
}
const button=(action,text,css='primary',extra='')=>`<button class="${css}" data-action="${action}" ${extra}>${text}</button>`;
const heading=title=>`<header class="phone-heading">${button('back','‹','','aria-label="Voltar"')}<h2>${esc(title)}</h2></header>`;
const page=(title,html)=>heading(title)+`<div class="phone-body">${html}</div>`;
const hint=text=>`<p class="hint">${esc(text)}</p>`;
const callout=(text,kind='')=>`<div class="callout ${kind}">${esc(text)}</div>`;
const httpDescriptions={200:'OK',201:'Created',403:'Forbidden',404:'Not Found',405:'Method Not Allowed',409:'Conflict',422:'Unprocessable Content',500:'Internal Server Error',503:'Service Unavailable'};
function toast(text,phone=false){const el=$(phone?'#phone-toast':'#global-toast');el.textContent=text;el.classList.add('visible');setTimeout(()=>el.classList.remove('visible'),5500);}
function highlight(value){const raw=esc(value===undefined?'Sem conteúdo':JSON.stringify(value,null,2));return raw.replace(/(&quot;(?:[^&]|&(?!quot;))*?&quot;)(\s*:)?|\b(-?\d+(?:\.\d+)?)\b|\b(true|false|null)\b/g,(match,string,key,number,bool)=>string?`<span class="${key?'json-key':'json-string'}">${string}</span>${key||''}`:number?`<span class="json-number">${number}</span>`:`<span class="json-bool">${bool}</span>`);}
let selectedHTTP=null,inspectionSnapshot=null,inspectorReturnFocus=null,documentationPromise=null,xrayRevision=0,toolGeneration=0;
const httpStatusLabel=status=>Number.isInteger(status)&&status>=100?`${status}${httpDescriptions[status]?' '+httpDescriptions[status]:''}`:'Sem resposta HTTP';
const httpDurationLabel=elapsed=>Number.isFinite(elapsed)&&elapsed>=0?`${Math.round(elapsed)} ms`:'—';
function clearXray(){
  closeHistory();closeInspector();xrayRevision++;selectedHTTP=null;
  const corr=$('#correlation');
  if(corr)corr.textContent='Clique em qualquer endpoint ou seta para inspecionar JSON + SQL · dados 100% fictícios';
}
function showHTTP(path,method,request,response,status,elapsed,presence={}){
  const hasRequestBody=presence.hasRequestBody??(request!==null&&request!==undefined);
  const hasResponseBody=presence.hasResponseBody??(response!==null&&response!==undefined);
  selectedHTTP=structuredClone({
    path,method,request,response,status,elapsed,hasRequestBody,hasResponseBody,
    operacoes_banco:presence.operacoes_banco||[],
    tabelas_tocadas:presence.tabelas_tocadas||[],
    servico_origem:presence.servico_origem||null,
    servico_destino:presence.servico_destino||null,
  });
  const corr=$('#correlation');
  if(corr)corr.textContent=`Última chamada: ${method} ${path} · HTTP ${httpStatusLabel(status)} · Correlation-ID: ${response?.meta?.correlation_id||'—'} · Clique em qualquer nó/seta para ver JSON + SQL`;
}
function remember(item){
  const session=item.response?.meta?.sessao_id;if(session&&state.session&&session!==state.session)return;
  const key=item.callId||[item.response?.meta?.correlation_id,item.path,item.method].join('|');
  const existing=state.historyKeys.get(key);
  if(existing){
    if(item.operacoes_banco?.length)existing.operacoes_banco=item.operacoes_banco;
    if(item.tabelas_tocadas?.length)existing.tabelas_tocadas=item.tabelas_tocadas;
    if(item.servico_origem)existing.servico_origem=item.servico_origem;
    if(item.servico_destino)existing.servico_destino=item.servico_destino;
    return;
  }
  state.historyKeys.set(key,item);
  state.history.unshift(item);
  if(state.history.length>200){const removed=state.history.pop();const rk=removed.callId||[removed.response?.meta?.correlation_id,removed.path,removed.method].join('|');state.historyKeys.delete(rk);}
  $('#history-count').textContent=`${state.history.length} ${state.history.length===1?'chamada':'chamadas'}`;
}
function queueJSONLayout(){}

function clearSessionHistory(){
  closeHistory();state.history=[];state.historyKeys.clear();$('#history-count').textContent='0 chamadas';
}

let historySnapshot=[];
function closeHistory(){if($('#history-dialog').open)$('#history-dialog').close();historySnapshot=[];}
function openHistory(){
  if($('#history-dialog').open)return;
  for(const dialog of $$('dialog[open]'))dialog.close();
  $('.tools').removeAttribute('open');
  historySnapshot=structuredClone(state.history);
  $('#history-context').textContent=`${historySnapshot.length} ${historySnapshot.length===1?'chamada':'chamadas'} · Clique em qualquer chamada para abrir JSON + SQL.`;
  $('#history-empty').hidden=historySnapshot.length>0;
  $('#history-list').innerHTML=historySnapshot.map((h,i)=>{
    const tbls=(h.tabelas_tocadas||[]).length;
    return `<li><button data-history="${i}">${esc(h.status)} · ${esc(h.method)} ${esc(h.path)} ${h.response?.meta?.origem_api?.startsWith('EXTERNA')?'↗ EXTERNA ':''}${tbls?`· ${tbls} tab. SQL`:''}</button></li>`;
  }).join('');
  $('#history-dialog').showModal();$('#close-history').focus();
}
function selectHistory(index){
  const item=historySnapshot[index];if(!item||!$('#history-dialog').open)return;
  closeHistory();xrayRevision++;
  showHTTP(item.path,item.method,item.request,item.response,item.status,item.elapsed,item);
  openFlowCallPopup($('#open-history'));
}

// A visualização captura a chamada selecionada e nunca reexecuta sua operação.
function finishInspection(){
  inspectionSnapshot=null;
  const focus=inspectorReturnFocus;inspectorReturnFocus=null;
  if(focus?.isConnected&&!$('dialog[open]'))focus.focus();
}
function closeInspector(){
  if(!$('#inspector-dialog').open)return;
  $('#inspector-dialog').close();finishInspection();
}
function beginInspection(kind,opener){
  if(!selectedHTTP)return null;
  closeHistory();
  if($('#tool-dialog').open)$('#tool-dialog').close();
  closeInspector();
  inspectorReturnFocus=opener||document.activeElement;
  const snapshot=structuredClone(selectedHTTP);inspectionSnapshot=snapshot;
  const dialog=$('#inspector-dialog');dialog.dataset.kind=kind;
  $('#inspector-title').textContent=kind==='documentation'?'Documentação da API':`${kind==='request'?'Request':'Response'} completo`;
  const meta=snapshot.response?.meta||{};
  $('#inspector-context').textContent=`${snapshot.method} ${snapshot.path} · HTTP ${httpStatusLabel(snapshot.status)} · ${meta.origem_api||'Origem não informada'} · Correlação ${meta.correlation_id||'não informada'}`;
  $('#inspector-content').textContent='Carregando documentação…';
  dialog.showModal();$('#close-inspector').focus();
  return snapshot;
}
function openJSON(kind,opener){
  if(!selectedHTTP?.[kind==='request'?'hasRequestBody':'hasResponseBody'])return;
  const snapshot=beginInspection(kind,opener);if(!snapshot)return;
  $('#inspector-content').innerHTML=`<pre class="inspector-json" tabindex="0">${highlight(snapshot[kind])}</pre>`;
}
function sqlSectionHTML(ops,tables){
  const chips=(tables||[]).map(t=>{
    const isWrite=t.escritas>0;
    const parts=[];
    if(t.leituras>0)parts.push(`${t.leituras}R`);
    if(t.escritas>0)parts.push(`${t.escritas}W`);
    return `<span class="sql-table-chip ${isWrite?'is-write':''}">${esc(t.tabela)} · ${esc(parts.join(' / '))}</span>`;
  }).join('');
  const list=(ops||[]).map(op=>`<li><span class="sql-verb ${esc(op.operacao)}">${esc(op.operacao)}</span><code class="sql-code">${esc(op.sql_resumido)}</code></li>`).join('');
  if(!ops||!ops.length){
    return `<section class="inspector-sql-block"><h3>Operações no Banco SQLite</h3><p class="hint" style="margin:0">Nenhuma query SQL direta executada por este endpoint (orquestração HTTP pura ou resposta em cache/memória).</p></section>`;
  }
  return `<section class="inspector-sql-block"><h3>Operações no Banco SQLite (${ops.length} consulta${ops.length===1?'':'s'} · ${tables.length} tabela${tables.length===1?'':'s'})</h3><div class="sql-table-chips">${chips}</div><ol class="sql-ops-list">${list}</ol></section>`;
}
function openFlowCallPopup(opener){
  const snapshot=beginInspection('call',opener);if(!snapshot)return;
  const meta=snapshot.response?.meta||{};
  const isExt=Boolean(meta.origem_api?.startsWith('EXTERNA')||snapshot.path.startsWith('/external/'));
  $('#inspector-title').textContent=`${snapshot.method} ${snapshot.path}`;
  const blocks=[`
    <div class="inspector-meta-grid">
      <div class="inspector-meta-card"><small>Origem</small><strong>${esc(isExt?`EXTERNA · ${meta.entidade_externa||meta.origem_api}`:'API INTERNA')}</strong></div>
      <div class="inspector-meta-card"><small>Status HTTP</small><strong>${esc(httpStatusLabel(snapshot.status))}</strong></div>
      <div class="inspector-meta-card"><small>Duração</small><strong>${esc(httpDurationLabel(snapshot.elapsed))}</strong></div>
      <div class="inspector-meta-card"><small>Contrato</small><strong><button type="button" class="web-back-btn" data-open-api-doc>Ver schema OpenAPI</button></strong></div>
    </div>`,
    sqlSectionHTML(snapshot.operacoes_banco,snapshot.tabelas_tocadas),
  ];
  if(snapshot.hasRequestBody){
    blocks.push(`<section class="inspector-json-block"><h3>Request (JSON enviado)</h3><pre class="inspector-json" tabindex="0">${highlight(snapshot.request)}</pre></section>`);
  }
  blocks.push(`<section class="inspector-json-block"><h3>Response (JSON retornado)</h3><pre class="inspector-json" tabindex="0">${highlight(snapshot.response)}</pre></section>`);
  $('#inspector-content').innerHTML=blocks.join('');
}
function openTopologyEndpointModal(ep,opener){
  closeHistory();
  if($('#tool-dialog').open)$('#tool-dialog').close();
  closeInspector();
  inspectorReturnFocus=opener||document.activeElement;
  selectedHTTP={path:ep.path,method:ep.metodo,request:null,response:null,status:null,elapsed:null,hasRequestBody:false,hasResponseBody:false,operacoes_banco:[],tabelas_tocadas:[]};
  const dialog=$('#inspector-dialog');dialog.dataset.kind='topology';
  $('#inspector-title').textContent=`${ep.metodo} ${ep.path}`;
  $('#inspector-context').textContent=`${ep.entidade?`API EXTERNA · ${ep.entidade}`:`API INTERNA · ${ep.dominio||'Banestes'}`} · Mapeamento arquitetural (não executada nesta interação)`;
  const reads=(ep.tabelas_leitura||[]).map(t=>`<span class="sql-table-chip">${esc(t)} · SELECT</span>`).join('')||'<span class="hint">Nenhuma</span>';
  const writes=(ep.tabelas_escrita||[]).map(t=>`<span class="sql-table-chip is-write">${esc(t)} · WRITE</span>`).join('')||'<span class="hint">Nenhuma</span>';
  const children=(ep.chama_endpoints||[]).map(c=>`<li><code class="sql-code">${esc(c)}</code></li>`).join('');
  $('#inspector-content').innerHTML=`
    <div class="inspector-meta-grid">
      <div class="inspector-meta-card"><small>Função</small><strong>${esc(ep.resumo||'Endpoint do simulador')}</strong></div>
      <div class="inspector-meta-card"><small>Canais</small><strong>${esc((ep.canais||['Via orquestração interna']).join(', '))}</strong></div>
      <div class="inspector-meta-card"><small>Contrato</small><strong><button type="button" class="web-back-btn" data-open-api-doc>Ver schema OpenAPI</button></strong></div>
    </div>
    ${children?`<section class="inspector-sql-block"><h3>Subchamadas HTTP (Ida)</h3><ol class="sql-ops-list">${children}</ol></section>`:''}
    <section class="inspector-sql-block">
      <h3>Tabelas SQLite mapeadas</h3>
      <p class="hint" style="margin:0 0 6px">Leitura (SELECT):</p><div class="sql-table-chips">${reads}</div>
      <p class="hint" style="margin:8px 0 6px">Escrita (INSERT / UPDATE / DELETE):</p><div class="sql-table-chips">${writes}</div>
    </section>
    <p class="inspector-note">Execute o fluxo correspondente no simulador para inspecionar o JSON real de ida/volta e as queries SQL executadas ao vivo.</p>`;
  dialog.showModal();$('#close-inspector').focus();
}
async function loadDocumentation(){
  if(!documentationPromise)documentationPromise=(async()=>{
    const controller=new AbortController(),timeout=setTimeout(()=>controller.abort(),10000);
    try{const response=await fetch(new URL('openapi.json',new URL('.',location.href)),{signal:controller.signal,cache:'no-store'});
      if(!response.ok)throw new Error('Schema indisponível');
      const schema=await response.json();if(!schema.paths)throw new Error('Schema inválido');return schema;
    }finally{clearTimeout(timeout);}
  })().catch(error=>{documentationPromise=null;throw error;});
  return documentationPromise;
}
function findDocumentedOperation(schema,path,method){
  const pathname=new URL(path,location.origin).pathname;
  const candidates=Object.keys(schema.paths||{}).sort((a,b)=>{
    const dynamic=p=>p.split('/').filter(s=>/^\{[^}]+\}$/.test(s)).length;
    return dynamic(a)-dynamic(b)||b.length-a.length;
  });
  for(const template of candidates){
    const actual=pathname.split('/'),parts=template.split('/');
    if(parts.length!==actual.length)continue;
    if(!parts.every((part,i)=>/^\{[^}]+\}$/.test(part)?actual[i].length>0:part===actual[i]))continue;
    const item=schema.paths[template],operation=item[method.toLowerCase()];
    if(operation)return {template,operation,parameters:[...(item.parameters||[]),...(operation.parameters||[])]};
  }
  return null;
}
function schemaHTML(input,document,seen=[],depth=0){
  if(!input||typeof input!=='object')return '<p>Schema não informado.</p>';
  if(depth>24)return '<p>Estrutura aninhada: consulte a definição completa no OpenAPI.</p>';
  let schema=input;
  if(schema.$ref){
    const prefix='#/components/schemas/';
    if(!schema.$ref.startsWith(prefix))return '<p>Referência externa não carregada.</p>';
    const name=schema.$ref.slice(prefix.length).replace(/~1/g,'/').replace(/~0/g,'~');
    if(seen.includes(name))return `<p>Referência recursiva: <code>${esc(name)}</code></p>`;
    const definitions=document.components?.schemas||{};
    if(!Object.hasOwn(definitions,name))return `<p>Definição indisponível: ${esc(name)}</p>`;
    return schemaHTML({...definitions[name],...Object.fromEntries(Object.entries(schema).filter(([key])=>key!=='$ref'))},document,[...seen,name],depth+1);
  }
  const restrictions=['enum','format','pattern','minimum','maximum','exclusiveMinimum','exclusiveMaximum','multipleOf','minLength','maxLength','minItems','maxItems','default','nullable','additionalProperties'];
  let result=`<p class="schema-type"><strong>${esc(schema.type||'objeto / composição')}</strong>${schema.title?' · '+esc(schema.title):''}</p>`;
  if(schema.description)result+=`<p>${esc(schema.description)}</p>`;
  result+=restrictions.filter(key=>schema[key]!==undefined&&typeof schema[key]!=='object').map(key=>`<span class="schema-constraint">${esc(key)}: ${esc(JSON.stringify(schema[key]))}</span>`).join('');
  if(schema.enum)result+=`<p>Valores aceitos: <code>${esc(JSON.stringify(schema.enum))}</code></p>`;
  for(const composition of ['allOf','anyOf','oneOf'])if(schema[composition])result+=`<div class="schema-nesting"><strong>${composition}</strong>${schema[composition].map(value=>schemaHTML(value,document,seen,depth+1)).join('')}</div>`;
  for(const [name,value] of Object.entries(schema.properties||{}))result+=`<details class="schema-field" ${depth<2?'open':''}><summary><code>${esc(name)}</code> <small>${schema.required?.includes(name)?'obrigatório':'opcional'}</small></summary>${schemaHTML(value,document,seen,depth+1)}</details>`;
  if(schema.items)result+=`<details class="schema-field"><summary>Itens da lista</summary>${schemaHTML(schema.items,document,seen,depth+1)}</details>`;
  if(schema.additionalProperties&&typeof schema.additionalProperties==='object')result+=`<details class="schema-field"><summary>Valores do mapa</summary>${schemaHTML(schema.additionalProperties,document,seen,depth+1)}</details>`;
  return result;
}
function mediaHTML(content,schema){return Object.entries(content||{}).map(([type,media])=>`<h4>${esc(type)}</h4>${schemaHTML(media.schema,schema)}`).join('')||'<p>Sem corpo documentado.</p>';}

async function openEndpointDocumentation(opener){
 const snapshot=beginInspection('documentation',opener);if(!snapshot)return;
 try{const schema=await loadDocumentation(),found=findDocumentedOperation(schema,snapshot.path,snapshot.method);
 if(inspectionSnapshot!==snapshot||!$('#inspector-dialog').open)return;
 if(!found)throw new Error('Contrato não encontrado');
 $('#inspector-title').textContent=found.operation.summary||'Documentação da operação';
 $('#inspector-content').innerHTML=`<h3>${esc(snapshot.method)} ${esc(found.template)}</h3><p>Operação do núcleo bancário básico, com dados fictícios.</p><h3>Request</h3>${mediaHTML(found.operation.requestBody?.content,schema)}<h3>Respostas</h3>${Object.entries(found.operation.responses).map(([status,value])=>`<details><summary>HTTP ${esc(status)} · ${esc(value.description)}</summary>${mediaHTML(value.content,schema)}</details>`).join('')}`;
 }catch(error){$('#inspector-content').textContent='Contrato indisponível. Consulte OpenAPI /docs.';}
}
// CHG-69: Diagrama Ponta a Ponta (Sequência ao vivo + Mapa completo) no lugar de Fluxo e Raio-X.
let flowGeneration=0,flowContext=null;
const flowPollTimers=new Set();
let mapEdgesFrame=null;
function cancelFlowPolling(){
  for(const timer of flowPollTimers)clearInterval(timer);
  flowPollTimers.clear();
}
function queueFlowConnections(){queueMapEdges();}
function clearFlow(){
  cancelFlowPolling();flowGeneration++;flowContext=null;
  state.flowMode='AGUARDANDO';state.localAction='';state.activeCorrelation=null;state.events=[];state.flowResponse=null;
  state.diagram.selectedEndpoint=null;state.diagram.selectedTable=null;
  paintFlow();
}
function beginFlow(mode,{action='',path='',correlation=null,response=null}={}){
  cancelFlowPolling();
  flowContext={id:++flowGeneration,interaction:uuid(),mode,action,path,correlation,session:state.session,account:state.account,traceUnavailable:false,failure:null};
  state.flowMode=mode;state.localAction=action;state.activeCorrelation=correlation;state.events=[];state.flowResponse=response;
  paintFlow();
  return flowContext.id;
}
function localFlow(action){beginFlow('LOCAL',{action});}
function flowCurrent(id,correlation){return flowContext?.id===id&&flowContext.mode==='HTTP';}
function isExternalCall(call){
  return Boolean(call?.origem_api?.startsWith('EXTERNA')||call?.response?.meta?.origem_api?.startsWith('EXTERNA')||call?.endpoint?.startsWith('/external/'));
}
function shortenPath(path,max=44){
  if(!path)return '';
  const clean=String(path).replace(/^\/api\/v1/,'/v1').replace(/^\/external/,'/ext');
  return clean.length>max?clean.slice(0,max-1)+'…':clean;
}
function buildCallTree(rawEvents){
  const validId=value=>typeof value==='string'&&/^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i.test(value);
  const events=[...new Map((rawEvents||[]).filter(call=>{
    const meta=call.response?.meta||call;
    return call.formato==='HTTP_CALL_V1'&&(!flowContext||call.interacao_id===flowContext.interaction)&&validId(call.call_id)&&
      (!flowContext||!meta.sessao_id||meta.sessao_id===flowContext.session);
  }).map(call=>[call.call_id,call])).values()].sort((a,b)=>a.ordem_inicio-b.ordem_inicio);
  const byId=new Map(events.map(c=>[c.call_id,c]));
  const children=new Map();
  const roots=[];
  for(const call of events){
    const pid=call.parent_call_id&&byId.has(call.parent_call_id)&&call.parent_call_id!==call.call_id?call.parent_call_id:null;
    if(pid){if(!children.has(pid))children.set(pid,[]);children.get(pid).push(call);}
    else roots.push(call);
  }
  return {events,byId,children,roots};
}
function matchTopologyId(call,topology){
  if(!call||!topology)return null;
  const pathname=String(call.endpoint||'').split('?')[0];
  const actual=pathname.split('/');
  const pool=[...(topology.endpoints_internos||[]),...(topology.endpoints_externos||[])];
  for(const ep of pool){
    if(ep.metodo!==call.metodo)continue;
    const parts=ep.path.split('/');
    if(parts.length!==actual.length)continue;
    if(parts.every((part,i)=>/^\{[^}]+\}$/.test(part)?actual[i].length>0:part===actual[i]))return ep.id;
  }
  return null;
}
function updateDiagramMetrics(events){
  const el=$('#diagram-metrics');if(!el)return;
  if(!events.length){el.textContent='Aguardando interação no simulador';return;}
  const extCount=events.filter(isExternalCall).length;
  const tables=new Set();let totalSql=0;
  for(const c of events){
    for(const t of (c.tabelas_tocadas||[]))tables.add(t.tabela);
    totalSql+=(c.operacoes_banco||[]).length;
  }
  const root=events.find(c=>!c.parent_call_id)||events[0];
  const totalMs=root?.duracao_ms!=null?`${Math.round(root.duracao_ms)} ms`:'…';
  el.textContent=`${events.length} endpoint${events.length===1?'':'s'} · ${extCount} externa${extCount===1?'':'s'} · ${tables.size} tabela${tables.size===1?'':'s'} (${totalSql} SQL) · ${totalMs}`;
}
function renderSequenceDiagram(){
  const canvas=$('#sequence-canvas');if(!canvas)return;
  const {events,children,roots}=buildCallTree(state.events);
  updateDiagramMetrics(events);
  if(!events.length){
    const channelName=state.viewMode==='web'?'Agência Web':'App Banestes';
    canvas.innerHTML=`
      <div class="seq-empty">
        <h3>Diagrama de ida e volta pronto</h3>
        <p>Execute qualquer ação no simulador (<strong>Entrar</strong>, <strong>Pix</strong>, <strong>Painel de Dívidas</strong>, <strong>Empréstimos</strong> ou <strong>Disparar oferta</strong>) para visualizar todos os endpoints chamados até as tabelas reais do SQLite e o retorno completo.</p>
        <div class="seq-empty-lanes" aria-hidden="true">
          <div class="seq-empty-lane">${esc(channelName)}<small>Origem da ação</small></div>
          <div class="seq-empty-lane">API Interna<small>/api/v1/*</small></div>
          <div class="seq-empty-lane is-ext">APIs Externas<small>Caixa · Receita · Bacen</small></div>
          <div class="seq-empty-lane is-db">Banco SQLite<small>25 tabelas reais</small></div>
        </div>
        <button type="button" class="seq-empty-cta" data-diagram-tab="map">Explorar Mapa Completo de Endpoints →</button>
      </div>`;
    return;
  }
  const steps=[],activations=[];
  function emitCall(call,callerLane){
    const ext=isExternalCall(call);
    const destLane=ext?2:1;
    const goIdx=steps.length;
    const extTag=ext&&call.entidade_externa?`[${call.entidade_externa}] `:'';
    steps.push({
      direction:'go',kind:ext?'ext':'req',from:callerLane,to:destLane,
      label:`${call.metodo} ${shortenPath(call.endpoint,ext?46:52)}`,
      sublabel:extTag?extTag.trim():'',
      title:`IDA · ${call.metodo} ${call.endpoint}`,
      callId:call.call_id,call
    });
    for(const child of (children.get(call.call_id)||[]))emitCall(child,destLane);
    const sqlOps=call.operacoes_banco||[];
    const touched=call.tabelas_tocadas||[];
    if(touched.length){
      const hasWrite=touched.some(t=>t.escritas>0);
      const verbs=[...new Set(sqlOps.map(o=>o.operacao))].join('/');
      const names=touched.map(t=>t.tabela);
      const tablePreview=names.length<=3?names.join(', '):`${names.slice(0,3).join(', ')} (+${names.length-3})`;
      steps.push({
        direction:'go',kind:hasWrite?'sql-w':'sql-r',from:destLane,to:3,
        label:`${verbs||'SQL'} · ${tablePreview}`,
        sublabel:'',
        title:`IDA SQL · ${sqlOps.length} query(s) em ${names.join(', ')}`,
        callId:call.call_id,call
      });
      const writes=touched.reduce((s,t)=>s+t.escritas,0);
      const reads=touched.reduce((s,t)=>s+t.leituras,0);
      steps.push({
        direction:'back',kind:'ret-ok',from:3,to:destLane,
        label:writes?`COMMIT · ${writes} escrita${writes===1?'':'s'} / ${reads} leitura${reads===1?'':'s'}`:`OK · ${reads} leitura${reads===1?'':'s'} (${touched.length} tab.)`,
        sublabel:'',
        title:`VOLTA SQL · ${sqlOps.length} operação(ões) concluída(s)`,
        callId:call.call_id,call
      });
    }
    const isErr=call.status_http>=400;
    const statusText=call.estado==='INICIADO'?'Em andamento…':`HTTP ${call.status_http}${httpDescriptions[call.status_http]?' '+httpDescriptions[call.status_http]:''}`;
    const decision=call.response?.dados?.decisao||call.response?.erro?.codigo;
    const backLabel=`${statusText} · ${httpDurationLabel(call.duracao_ms)}${decision&&isErr?' · '+decision:decision==='SUPRIMIR'||decision==='ALERTAR'?' · '+decision:''}`;
    const backIdx=steps.length;
    steps.push({
      direction:'back',kind:isErr?'ret-err':'ret-ok',from:destLane,to:callerLane,
      label:backLabel,sublabel:'',
      title:`VOLTA · ${call.metodo} ${call.endpoint} → ${backLabel}`,
      callId:call.call_id,call
    });
    activations.push({lane:destLane,start:goIdx,end:backIdx,ext,isErr});
  }
  for(const root of roots)emitCall(root,0);

  const hasExt=events.some(isExternalCall);
  const W=1080,laneX=[118,430,740,975];
  const topY=68,rowH=48,bottomPad=34;
  const totalH=topY+steps.length*rowH+bottomPad+30;
  const channelTitle=state.viewMode==='web'?'Agência Web':'App Banestes';
  const lanes=[
    {x:laneX[0],title:channelTitle,sub:'Canal do cliente',bg:'#eef4ff',stroke:'#0052e0',fg:'#0800ce',dim:false},
    {x:laneX[1],title:'API Interna',sub:'/api/v1/* · FastAPI',bg:'#eef4ff',stroke:'#0052e0',fg:'#0800ce',dim:false},
    {x:laneX[2],title:'APIs Externas',sub:'Caixa · Receita · Bacen',bg:'#f5f0ff',stroke:'#7c3aed',fg:'#5b21b6',dim:!hasExt},
    {x:laneX[3],title:'Banco SQLite',sub:'25 tabelas reais',bg:'#eaf9f6',stroke:'#0f766e',fg:'#0f766e',dim:false},
  ];
  const colors={
    req:{stroke:'#0052e0',bg:'#e8f0ff',fg:'#082a7a',marker:'arrow-req'},
    ext:{stroke:'#7c3aed',bg:'#f3ebff',fg:'#4c1d95',marker:'arrow-ext'},
    'sql-r':{stroke:'#0f766e',bg:'#e6f7f5',fg:'#0b524c',marker:'arrow-sql-r'},
    'sql-w':{stroke:'#d97706',bg:'#fff4df',fg:'#92400e',marker:'arrow-sql-w'},
    'ret-ok':{stroke:'#059669',bg:'#e8f9ef',fg:'#065f46',marker:'arrow-ret-ok'},
    'ret-err':{stroke:'#dc2626',bg:'#ffecea',fg:'#991b1b',marker:'arrow-ret-err'},
  };
  const markers=Object.entries(colors).map(([k,c])=>`<marker id="${c.marker}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 1.2 L 9 5 L 0 8.8 z" fill="${c.stroke}"/></marker>`).join('');
  const laneHeaders=lanes.map(l=>`
    <g opacity="${l.dim?0.48:1}">
      <line x1="${l.x}" y1="${topY-8}" x2="${l.x}" y2="${totalH-26}" stroke="${l.stroke}" stroke-opacity="0.32" stroke-width="2" stroke-dasharray="5 5"/>
      <rect x="${l.x-82}" y="10" width="164" height="46" rx="11" fill="${l.bg}" stroke="${l.stroke}" stroke-width="1.6"/>
      <text x="${l.x}" y="30" text-anchor="middle" font-size="13" font-weight="900" fill="${l.fg}">${esc(l.title)}</text>
      <text x="${l.x}" y="46" text-anchor="middle" font-size="10" font-weight="700" fill="#475569">${esc(l.sub)}</text>
      <rect x="${l.x-54}" y="${totalH-26}" width="108" height="20" rx="6" fill="${l.bg}" stroke="${l.stroke}" stroke-opacity="0.5" stroke-width="1"/>
      <text x="${l.x}" y="${totalH-13}" text-anchor="middle" font-size="10" font-weight="800" fill="${l.fg}">${esc(l.title)}</text>
    </g>`).join('');

  const actBars=activations.map(a=>{
    const x=laneX[a.lane]-6;
    const y1=topY+a.start*rowH+18;
    const y2=topY+a.end*rowH+28;
    const fill=a.isErr?'#fecaca':a.ext?'#ddd6fe':'#bfdbfe';
    const stroke=a.isErr?'#dc2626':a.ext?'#7c3aed':'#0052e0';
    return `<rect x="${x}" y="${y1}" width="12" height="${Math.max(16,y2-y1)}" rx="4" fill="${fill}" stroke="${stroke}" stroke-width="1.3"/>`;
  }).join('');

  const stepSVG=steps.map((s,idx)=>{
    const y=topY+idx*rowH+26;
    const c=colors[s.kind]||colors.req;
    const dashed=s.direction==='back'?'stroke-dasharray="6 4"':'';
    const x1=laneX[s.from],x2=laneX[s.to];
    const num=`#${idx+1}`;
    if(s.from===s.to){
      const loopX=x1+50,pillX=loopX+8;
      const text=s.label.length>46?s.label.slice(0,45)+'…':s.label;
      const pillW=Math.min(310,Math.max(120,text.length*6.1+34));
      return `
        <g class="seq-step" role="button" tabindex="0" data-call-id="${esc(s.callId)}" data-endpoint="${esc(s.call.endpoint||'')}" data-direction="${esc(s.direction)}" data-step-kind="${esc(s.kind)}" aria-label="${esc(s.title)}">
          <title>${esc(s.title)} (clique para detalhes JSON + SQL)</title>
          <path d="M ${x1+6} ${y-8} H ${loopX} V ${y+8} H ${x1+10}" fill="none" stroke="${c.stroke}" stroke-width="2.1" ${dashed} marker-end="url(#${c.marker})"/>
          <rect class="seq-pill-bg" x="${pillX}" y="${y-12}" width="${pillW}" height="24" rx="7" fill="${c.bg}" stroke="${c.stroke}" stroke-width="1.1"/>
          <text x="${pillX+8}" y="${y+3}" font-size="10.5" font-weight="800" fill="${c.fg}" font-family="Consolas,monospace">${esc(num+' '+text)}</text>
        </g>`;
    }
    const goingRight=x2>x1;
    const startX=goingRight?x1+8:x1-8;
    const endX=goingRight?x2-10:x2+10;
    const midX=(startX+endX)/2;
    const span=Math.abs(endX-startX);
    const maxChars=Math.max(26,Math.floor((span-18)/5.9));
    const text=s.label.length>maxChars?s.label.slice(0,maxChars-1)+'…':s.label;
    const pillW=Math.min(span-8,Math.max(115,text.length*5.9+34));
    const pillX=midX-pillW/2;
    return `
      <g class="seq-step" role="button" tabindex="0" data-call-id="${esc(s.callId)}" data-endpoint="${esc(s.call.endpoint||'')}" data-direction="${esc(s.direction)}" data-step-kind="${esc(s.kind)}" aria-label="${esc(s.title)}">
        <title>${esc(s.title)} (clique para detalhes JSON + SQL)</title>
        <line x1="${startX}" y1="${y+5}" x2="${endX}" y2="${y+5}" stroke="${c.stroke}" stroke-width="2.2" ${dashed} marker-end="url(#${c.marker})"/>
        <rect class="seq-pill-bg" x="${pillX}" y="${y-19}" width="${pillW}" height="21" rx="6" fill="${c.bg}" stroke="${c.stroke}" stroke-width="1.1"/>
        <text x="${midX}" y="${y-5}" text-anchor="middle" font-size="10.5" font-weight="800" fill="${c.fg}" font-family="Consolas,monospace">${esc(num+' '+text)}</text>
      </g>`;
  }).join('');

  canvas.innerHTML=`<svg id="seq-svg" class="seq-svg" viewBox="0 0 ${W} ${totalH}" role="img" aria-label="Diagrama de sequência de ida e volta dos endpoints até o banco SQLite"><defs>${markers}</defs>${laneHeaders}${actBars}${stepSVG}</svg>`;
}

function getActiveTopologyState(){
  const topo=state.diagram.topology;
  const activeEndpoints=new Map();
  const activeTables=new Map();
  const activeEdges=new Set();
  const {events,byId}=buildCallTree(state.events);
  const channelId=state.viewMode==='web'?'AGENCIA_WEB':'APP_MOBILE';
  if(!topo||!events.length)return {activeEndpoints,activeTables,activeEdges,channelId:null,hasEvents:false};
  for(const call of events){
    const tid=matchTopologyId(call,topo);
    if(tid){
      activeEndpoints.set(tid,{call,status:call.status_http,isErr:call.status_http>=400,isExternal:isExternalCall(call)});
      if(!call.parent_call_id)activeEdges.add(`CH:${channelId}->EP:${tid}`);
      else{
        const parent=byId.get(call.parent_call_id);
        const ptid=matchTopologyId(parent,topo);
        if(ptid)activeEdges.add(`EP:${ptid}->EP:${tid}`);
      }
      for(const t of (call.tabelas_tocadas||[])){
        const prev=activeTables.get(t.tabela)||{leituras:0,escritas:0};
        prev.leituras+=t.leituras;prev.escritas+=t.escritas;
        activeTables.set(t.tabela,prev);
        activeEdges.add(`EP:${tid}->TB:${t.tabela}:${t.escritas>0?'W':'R'}`);
      }
    }
  }
  return {activeEndpoints,activeTables,activeEdges,channelId,hasEvents:true};
}

function computeSelectionHighlight(topo){
  const selEp=state.diagram.selectedEndpoint,selTb=state.diagram.selectedTable;
  if(!topo||(!selEp&&!selTb))return null;
  const eps=new Set(),tables=new Set(),channels=new Set(),edges=new Set();
  const all=[...(topo.endpoints_internos||[]),...(topo.endpoints_externos||[])];
  const byId=new Map(all.map(e=>[e.id,e]));
  if(selEp&&byId.has(selEp)){
    const visit=(id,seen=new Set())=>{
      if(seen.has(id))return;seen.add(id);eps.add(id);
      const ep=byId.get(id);if(!ep)return;
      for(const ch of (ep.canais||[])){channels.add(ch);edges.add(`CH:${ch}->EP:${id}`);}
      for(const child of (ep.chama_endpoints||[])){edges.add(`EP:${id}->EP:${child}`);visit(child,seen);}
      for(const t of (ep.tabelas_leitura||[])){tables.add(t);edges.add(`EP:${id}->TB:${t}:R`);}
      for(const t of (ep.tabelas_escrita||[])){tables.add(t);edges.add(`EP:${id}->TB:${t}:W`);}
    };
    visit(selEp);
    for(const ep of all){
      if((ep.chama_endpoints||[]).includes(selEp)){
        eps.add(ep.id);edges.add(`EP:${ep.id}->EP:${selEp}`);
        for(const ch of (ep.canais||[])){channels.add(ch);edges.add(`CH:${ch}->EP:${ep.id}`);}
      }
    }
  }else if(selTb){
    tables.add(selTb);
    for(const ep of all){
      const r=(ep.tabelas_leitura||[]).includes(selTb);
      const w=(ep.tabelas_escrita||[]).includes(selTb);
      if(r||w){
        eps.add(ep.id);
        edges.add(`EP:${ep.id}->TB:${selTb}:${w?'W':'R'}`);
        for(const ch of (ep.canais||[])){channels.add(ch);edges.add(`CH:${ch}->EP:${ep.id}`);}
        for(const parent of all){
          if((parent.chama_endpoints||[]).includes(ep.id)){
            eps.add(parent.id);edges.add(`EP:${parent.id}->EP:${ep.id}`);
            for(const ch of (parent.canais||[])){channels.add(ch);edges.add(`CH:${ch}->EP:${parent.id}`);}
          }
        }
      }
    }
  }
  return {eps,tables,channels,edges};
}

function renderTopologyMap(){
  const topo=state.diagram.topology;
  const stage=$('#map-stage');if(!stage)return;
  if(!topo){
    $('#map-col-internal').innerHTML='<p class="hint">Carregando topologia de endpoints e tabelas…</p>';
    return;
  }
  const domains=['TODOS',...new Set((topo.endpoints_internos||[]).map(e=>e.dominio))];
  $('#map-domains').innerHTML=domains.map(d=>`<button type="button" class="map-domain-chip ${state.diagram.domain===d?'is-active':''}" data-map-domain="${esc(d)}">${esc(d==='TODOS'?'Todos ('+topo.totais.endpoints_internos+')':d)}</button>`).join('');
  const live=getActiveTopologyState();
  const sel=computeSelectionHighlight(topo);
  const onlyActive=state.diagram.onlyActive&&live.hasEvents;
  $('#map-only-active').setAttribute('aria-pressed',String(onlyActive));
  $('#map-clear-selection').hidden=!(state.diagram.selectedEndpoint||state.diagram.selectedTable);

  const query=(state.diagram.search||'').trim().toLowerCase();
  const matchesQuery=text=>!query||String(text).toLowerCase().includes(query);

  const hasHighlight=Boolean(sel||live.hasEvents);
  stage.classList.toggle('has-highlight',hasHighlight);
  const isEpHit=id=>sel?sel.eps.has(id):live.activeEndpoints.has(id);
  const isTbHit=tb=>sel?sel.tables.has(tb):live.activeTables.has(tb);
  const isChHit=ch=>sel?sel.channels.has(ch):live.channelId===ch;

  $('#map-col-channels').innerHTML=`<div class="map-col-title">1. Canais</div>`+(topo.canais||[]).map(c=>`
    <div class="map-node is-channel ${isChHit(c.id)?'is-hit':''}" data-map-channel="${esc(c.id)}">
      <strong>${esc(c.nome)}</strong>
      <small>${esc(c.descricao)}</small>
    </div>`).join('');

  const filteredInternal=(topo.endpoints_internos||[]).filter(ep=>{
    if(state.diagram.domain!=='TODOS'&&ep.dominio!==state.diagram.domain)return false;
    if(onlyActive&&!live.activeEndpoints.has(ep.id))return false;
    if(query&&!(matchesQuery(ep.id)||matchesQuery(ep.resumo)||ep.tabelas_leitura.some(matchesQuery)||ep.tabelas_escrita.some(matchesQuery)))return false;
    return true;
  });
  const groupedInt=new Map();
  for(const ep of filteredInternal){if(!groupedInt.has(ep.dominio))groupedInt.set(ep.dominio,[]);groupedInt.get(ep.dominio).push(ep);}
  $('#map-col-internal').innerHTML=`<div class="map-col-title">2. API Interna (${filteredInternal.length}/${topo.totais.endpoints_internos})</div>`+[...groupedInt.entries()].map(([dom,list])=>`
    <div class="map-group">
      <div class="map-group-title">${esc(dom)}</div>
      ${list.map(ep=>{
        const hitInfo=live.activeEndpoints.get(ep.id);
        const badge=hitInfo?`<span class="map-badge ${hitInfo.isErr?'err':'ok'}">${esc(hitInfo.status)}</span>`:'';
        return `<button type="button" class="map-node ${isEpHit(ep.id)?'is-hit':''} ${state.diagram.selectedEndpoint===ep.id?'is-selected':''}" data-map-endpoint="${esc(ep.id)}" title="${esc(ep.resumo)}"><span class="map-method ${esc(ep.metodo)}">${esc(ep.metodo)}</span><span class="map-path">${esc(ep.path.replace(/^\/api\/v1/,''))}</span>${badge}</button>`;
      }).join('')}
    </div>`).join('')||'<p class="hint">Nenhum endpoint corresponde ao filtro.</p>';

  const filteredExt=(topo.endpoints_externos||[]).filter(ep=>{
    if(onlyActive&&!live.activeEndpoints.has(ep.id))return false;
    if(query&&!(matchesQuery(ep.id)||matchesQuery(ep.entidade)||ep.tabelas_leitura.some(matchesQuery)))return false;
    return true;
  });
  $('#map-col-external').innerHTML=`<div class="map-col-title">3. APIs Externas (${filteredExt.length}/${topo.totais.endpoints_externos})</div><div class="map-group">`+(filteredExt.map(ep=>{
    const hitInfo=live.activeEndpoints.get(ep.id);
    const badge=hitInfo?`<span class="map-badge ${hitInfo.isErr?'err':'ok'}">${esc(hitInfo.status)}</span>`:'';
    return `<button type="button" class="map-node is-external ${isEpHit(ep.id)?'is-hit':''} ${state.diagram.selectedEndpoint===ep.id?'is-selected':''}" data-map-endpoint="${esc(ep.id)}" title="${esc(ep.entidade+' — '+ep.resumo)}"><span class="map-method ${esc(ep.metodo)}">${esc(ep.metodo)}</span><span class="map-path">${esc(ep.entidade)}<br><small style="font-weight:500;color:#5b21b6">${esc(ep.path.replace(/^\/external/,''))}</small></span>${badge}</button>`;
  }).join('')||'<p class="hint">Sem externas neste filtro.</p>')+'</div>';

  $('#map-col-db').innerHTML=`<div class="map-col-title">4. Banco SQLite (${topo.totais.tabelas_banco} tabelas)</div>`+(topo.camadas_banco||[]).map(g=>{
    const tables=g.tabelas.filter(t=>{
      if(onlyActive&&!live.activeTables.has(t))return false;
      if(query&&!matchesQuery(t)&&!filteredInternal.some(ep=>ep.tabelas_leitura.includes(t)||ep.tabelas_escrita.includes(t))&&!filteredExt.some(ep=>ep.tabelas_leitura.includes(t)||ep.tabelas_escrita.includes(t)))return false;
      return true;
    });
    if(!tables.length)return '';
    return `<div class="map-group"><div class="map-group-title" style="color:${esc(g.cor)}">${esc(g.nome)}</div>${tables.map(t=>{
      const th=live.activeTables.get(t);
      const writeHit=Boolean(th&&th.escritas>0);
      const badges=[];
      if(th?.leituras)badges.push(`<span class="map-badge read">${th.leituras}R</span>`);
      if(th?.escritas)badges.push(`<span class="map-badge write">${th.escritas}W</span>`);
      return `<button type="button" class="map-node is-table ${isTbHit(t)?'is-hit':''} ${writeHit?'is-write-hit':''} ${state.diagram.selectedTable===t?'is-selected':''}" data-map-table="${esc(t)}"><span>${esc(t)}</span><span>${badges.join(' ')}</span></button>`;
    }).join('')}</div>`;
  }).join('');

  queueMapEdges();
}

function queueMapEdges(){
  if(state.diagram.tab!=='map')return;
  if(mapEdgesFrame!==null)cancelAnimationFrame(mapEdgesFrame);
  mapEdgesFrame=requestAnimationFrame(()=>{mapEdgesFrame=null;drawMapEdges();});
}

function drawMapEdges(){
  const svg=$('#map-edges-svg'),stage=$('#map-stage'),topo=state.diagram.topology;
  if(!svg||!stage||!topo||state.diagram.tab!=='map')return;
  const rect=stage.getBoundingClientRect();
  if(!rect.width||!rect.height)return;
  svg.setAttribute('viewBox',`0 0 ${stage.scrollWidth} ${stage.scrollHeight}`);
  svg.setAttribute('width',stage.scrollWidth);
  svg.setAttribute('height',stage.scrollHeight);

  const pos=(el)=>{
    const r=el.getBoundingClientRect();
    return {
      left:r.left-rect.left+stage.scrollLeft,
      right:r.right-rect.left+stage.scrollLeft,
      cy:(r.top+r.bottom)/2-rect.top+stage.scrollTop,
    };
  };
  const chEls=new Map([...stage.querySelectorAll('[data-map-channel]')].map(el=>[el.dataset.mapChannel,pos(el)]));
  const epEls=new Map([...stage.querySelectorAll('[data-map-endpoint]')].map(el=>[el.dataset.mapEndpoint,pos(el)]));
  const tbEls=new Map([...stage.querySelectorAll('[data-map-table]')].map(el=>[el.dataset.mapTable,pos(el)]));

  const live=getActiveTopologyState();
  const sel=computeSelectionHighlight(topo);
  const activeSet=sel?sel.edges:live.activeEdges;
  const paths=[];
  const curve=(x1,y1,x2,y2,dy=0)=>{
    const dx=Math.max(26,Math.abs(x2-x1)*0.45);
    return `M ${x1} ${y1+dy} C ${x1+dx} ${y1+dy}, ${x2-dx} ${y2+dy}, ${x2} ${y2+dy}`;
  };
  const addEdge=(x1,y1,x2,y2,cls,active,isErr=false)=>{
    if(!active&&activeSet.size>0)return;
    paths.push(`<path class="map-edge-go ${cls} ${active?'is-active':''}" d="${curve(x1,y1,x2,y2,active?-2:0)}"/>`);
    if(active){
      paths.push(`<path class="map-edge-ret ${isErr?'is-err':''}" d="${curve(x2,y2,x1,y1,3)}"/>`);
    }
  };
  const all=[...(topo.endpoints_internos||[]),...(topo.endpoints_externos||[])];
  for(const ep of all){
    const epPos=epEls.get(ep.id);if(!epPos)continue;
    const hitInfo=live.activeEndpoints.get(ep.id);
    const isErr=Boolean(hitInfo?.isErr);
    for(const ch of (ep.canais||[])){
      const chPos=chEls.get(ch);if(!chPos)continue;
      const active=activeSet.has(`CH:${ch}->EP:${ep.id}`);
      addEdge(chPos.right,chPos.cy,epPos.left,epPos.cy,'',active,isErr);
    }
    for(const child of (ep.chama_endpoints||[])){
      const cPos=epEls.get(child);if(!cPos)continue;
      const active=activeSet.has(`EP:${ep.id}->EP:${child}`);
      const isExt=child.includes('/external/');
      if(isExt)addEdge(epPos.right,epPos.cy,cPos.left,cPos.cy,'is-ext',active,isErr);
      else if(active){
        const midX=epPos.left-14;
        paths.push(`<path class="map-edge-go is-active" d="M ${epPos.left} ${epPos.cy-2} C ${midX} ${epPos.cy-2}, ${midX} ${cPos.cy-2}, ${cPos.left} ${cPos.cy-2}"/>`);
      }
    }
    const tables=new Map();
    for(const t of (ep.tabelas_leitura||[]))tables.set(t,'R');
    for(const t of (ep.tabelas_escrita||[]))tables.set(t,'W');
    if(hitInfo){
      for(const t of (hitInfo.call.tabelas_tocadas||[]))tables.set(t.tabela,t.escritas>0?'W':'R');
    }
    for(const [tb,mode] of tables){
      const tbPos=tbEls.get(tb);if(!tbPos)continue;
      const active=activeSet.has(`EP:${ep.id}->TB:${tb}:W`)||activeSet.has(`EP:${ep.id}->TB:${tb}:R`);
      const isW=activeSet.has(`EP:${ep.id}->TB:${tb}:W`)||mode==='W';
      addEdge(epPos.right,epPos.cy,tbPos.left,tbPos.cy,isW?'is-sql-w':'is-sql-r',active,isErr);
    }
  }
  svg.innerHTML=paths.join('');
}

function setDiagramTab(tab){
  state.diagram.tab=tab==='map'?'map':'sequence';
  const isMap=state.diagram.tab==='map';
  $('#tab-seq').classList.toggle('is-active',!isMap);
  $('#tab-seq').setAttribute('aria-selected',String(!isMap));
  $('#tab-map').classList.toggle('is-active',isMap);
  $('#tab-map').setAttribute('aria-selected',String(isMap));
  $('#diagram-seq-view').hidden=isMap;
  $('#diagram-map-view').hidden=!isMap;
  if(isMap){renderTopologyMap();}
  else{renderSequenceDiagram();}
}

async function loadTopology(){
  const r=await api('api/v1/observabilidade/topologia','GET',null,null,true);
  if(r?.ok&&r.data){
    state.diagram.topology=r.data;
    if(state.diagram.tab==='map')renderTopologyMap();
  }
}

function paintFlow(response=null){
  if(!flowContext){if(state.flowMode==='LOCAL')localFlow('Abertura do app');}
  if(response)state.flowResponse=response;
  renderSequenceDiagram();
  if(state.diagram.tab==='map')renderTopologyMap();
}
async function readEvents(correlation,generation=flowContext?.id){
  if(!state.session||!flowCurrent(generation,correlation))return;
  const context=flowContext;
  try{
    const response=await fetch(new URL(`api/v1/observabilidade/interacoes/${context.interaction}/chamadas`,new URL('.',location.href)),{headers:{'X-Cliente-ID':String(state.client)}});
    if(!response.ok)throw new Error('Trace indisponível');
    const body=await response.json();if(!Array.isArray(body.dados?.itens))throw new Error('Trace inválido');
    if(!flowCurrent(generation,correlation))return;
    const merged=new Map(state.events.map(call=>[call.call_id,call]));
    for(const call of body.dados.itens){const prior=merged.get(call.call_id);if(prior&&prior.estado!=='INICIADO'&&call.estado==='INICIADO')continue;merged.set(call.call_id,call);}
    state.events=[...merged.values()].sort((a,b)=>a.ordem_inicio-b.ordem_inicio);context.traceUnavailable=false;
    for(const call of state.events)if(call.response!==null&&call.response!==undefined)remember({callId:call.call_id,path:call.endpoint,method:call.metodo,request:call.request,response:call.response,status:call.status_http,elapsed:call.duracao_ms,operacoes_banco:call.operacoes_banco||[],tabelas_tocadas:call.tabelas_tocadas||[],servico_origem:call.servico_origem,servico_destino:call.servico_destino,...traceBodyPresence(call)});
    paintFlow();
  }catch(error){if(flowCurrent(generation,correlation)){context.traceUnavailable=true;paintFlow();}console.debug('Trace indisponível',error);}
}
function traceBodyPresence(call){
  return {hasRequestBody:!['GET','HEAD'].includes(call.metodo)&&call.request!==null&&call.request!==undefined,
    hasResponseBody:call.response!==null&&call.response!==undefined};
}
function inspectCallById(callId,opener){
  const call=state.events.find(item=>item.call_id===callId);
  if(!call||call.response===null||call.response===undefined)return;
  const captured=state.history.find(item=>item.callId===call.call_id)||traceBodyPresence(call);
  xrayRevision++;
  showHTTP(call.endpoint,call.metodo,call.request,call.response,call.status_http,call.duracao_ms,{...captured,operacoes_banco:call.operacoes_banco||[],tabelas_tocadas:call.tabelas_tocadas||[]});
  openFlowCallPopup(opener);
}
$('#sequence-canvas').addEventListener('click',event=>{
  const step=event.target.closest('[data-call-id]');
  if(step)inspectCallById(step.dataset.callId,step);
});
$('#sequence-canvas').addEventListener('keydown',event=>{
  if(['Enter',' '].includes(event.key)&&event.target.dataset.callId){
    event.preventDefault();inspectCallById(event.target.dataset.callId,event.target);
  }
});
const mapResize=new ResizeObserver(()=>queueMapEdges());
mapResize.observe($('#map-stage'));

async function api(path,method='GET',body=null,key=null,technical=false){
 const session=state.session,correlation=uuid(),headers={'X-Correlation-ID':correlation,'X-Cliente-ID':String(state.client)};
 if(body!==null)headers['Content-Type']='application/json';
 if(technical)headers['X-Demo-Technical']='true';
 if(!technical){if(!flowContext)localFlow('Interação');flowContext.mode='HTTP';flowContext.correlation=correlation;state.flowMode='HTTP';state.activeCorrelation=correlation;headers['X-Interacao-ID']=flowContext.interaction;}
 const generation=flowContext?.id,timer=technical?null:setInterval(()=>readEvents(correlation,generation),120),started=performance.now();
 if(timer!==null)flowPollTimers.add(timer);
 try{const response=await fetch(new URL(path.replace(/^\//,''),new URL('.',location.href)),{method,headers,body:body===null?undefined:JSON.stringify(body)});
 const document=await response.json();if(session!==state.session)return {ok:false,status:409};
 if(!technical){const presence={hasRequestBody:body!==null,hasResponseBody:true};showHTTP('/'+path.replace(/^\//,''),method,body,document,response.status,performance.now()-started,presence);remember({callId:document.meta.call_id,path:'/'+path.replace(/^\//,''),method,request:body,response:document,status:response.status,elapsed:performance.now()-started,...presence});if(flowCurrent(generation,correlation)){await readEvents(correlation,generation);paintFlow(document);}}
 if(!response.ok&&!technical&&document.erro?.codigo!=='AUTORIZACAO_EXTERNA_NECESSARIA'&&!path.includes('ofertas/disparar'))toast(document.erro?.mensagem||'A operação não foi concluída.',true);
 return {ok:response.ok,status:response.status,data:document.dados,body:document};
 }catch(error){toast('Servidor indisponível. Confira o extrato antes de repetir uma operação.',true);throw error;}finally{clearInterval(timer);flowPollTimers.delete(timer);}
}
function go(screen,push=true){if(push&&screen!==state.screen)state.stack.push(state.screen);state.screen=screen;render();}
function back(){if(state.screen==='login')go('desktop',false);else go(state.stack.pop()||'home',false);}
function consentModalHTML(){
 if(!state.pendingConsent)return '';
 const term=externalTerms[state.pendingConsent.servico];if(!term)return '';
 return `<div id="consent-modal" class="offer-notice" role="dialog" aria-modal="true" aria-labelledby="consent-title"><section><header><h2 id="consent-title">${esc(term.titulo)}</h2><button type="button" data-action="cancel-consent" aria-label="Fechar">×</button></header><p>${esc(term.finalidade)}</p><p class="hint">Você pode cancelar esta autorização a qualquer momento em Menu → Autorizações externas.</p><button type="button" class="primary" data-action="confirm-consent">Autorizar consulta</button><button type="button" class="secondary" data-action="cancel-consent">Agora não</button></section></div>`;
}
function offerConsentModalHTML(){
 if(state.offerConsentModal){
  const items602=offerCatalog.filter(o=>o.norma_referencia==='BCB_602').map(o=>`<label class="offer-check"><input type="checkbox" name="offer" value="${esc(o.tipo_oferta)}"><span>${esc(o.nome)}</span></label>`).join('');
  const pixOffer=offerCatalog.find(o=>o.tipo_oferta==='CREDITO_NO_PIX');
  return `<div id="offer-consent-modal" class="offer-notice" role="dialog" aria-modal="true" aria-labelledby="offer-consent-title"><section><header><h2 id="offer-consent-title">Preferência de Ofertas</h2><button type="button" data-action="dismiss-offer-modal" aria-label="Fechar">×</button></header><p>Caro cliente, em atendimento às Resoluções BCB nº 602 e nº 603, selecione individualmente quais ofertas deseja receber. Todas começam desmarcadas.</p><form data-form="offer-consent-popup"><div class="offer-group"><h3>Ofertas de crédito (Res. BCB nº 602)</h3>${items602}</div><div class="offer-group is-pix"><h3>Crédito na iniciação do Pix (Res. BCB nº 603)</h3><label class="offer-check"><input type="checkbox" name="offer" value="${esc(pixOffer.tipo_oferta)}"><span><strong>${esc(pixOffer.nome)}</strong><small>Exibe Cartão de crédito ao fazer Pix. Em produção aplica-se carência de 24h.</small></span></label></div><button type="submit" class="primary">Salvar preferências</button><button type="button" class="secondary" data-action="decline-all-offers">Não quero receber ofertas</button></form></section></div>`;
 }
 if(state.offerSavedNotice){
  return `<div id="offer-saved-modal" class="offer-notice" role="dialog" aria-modal="true" aria-labelledby="offer-saved-title"><section><header><h2 id="offer-saved-title">Preferências salvas</h2><button type="button" data-action="close-offer-saved" aria-label="Fechar">×</button></header><p>Suas escolhas individuais foram gravadas com registro auditável de 5 anos. Você pode alterar ou revogar qualquer opção a qualquer momento em <strong>Menu → Preferências de Ofertas</strong>.</p><button type="button" class="primary" data-action="close-offer-saved">Ir para o início</button></section></div>`;
 }
 return '';
}
function accountsModalHTML(){
 if(!state.accountsModal)return '';
 const body=state.accounts.length?state.accounts.map(a=>`<button type="button" class="account-option ${a.id_conta===state.account?'is-selected':''}" data-account="${a.id_conta}"><span><strong>${esc(a.tipo_conta)} · ${esc(a.numero_conta)}${a.id_conta===state.account?' · Atual':''}</strong><small>${money(a.saldo_atual)} · Agência ${esc(a.numero_agencia)}</small></span></button>`).join(''):callout('Este cliente não possui conta. Seus cartões e empréstimos continuam disponíveis.');
 return `<div id="accounts-modal" class="offer-notice" role="dialog" aria-modal="true" aria-labelledby="accounts-modal-title"><section><header><h2 id="accounts-modal-title">Minhas contas</h2><button type="button" data-action="close-accounts-modal" aria-label="Fechar">×</button></header><p>Selecione a conta que deseja visualizar na tela inicial.</p>${body}<button type="button" class="secondary" data-action="close-accounts-modal">Fechar</button></section></div>`;
}
function mountDebtCharts(){
 if(typeof Chart==='undefined')return;
 if(state.screen==='debtSimulator'&&state.debtSimResult){
  const fut=state.debtSimResult.evolucao_futura||[];
  const simCanvas=$('#sim-future-chart');
  if(simCanvas){
   const labels=fut.map(m=>m.competencia.split('-').reverse().join('/'));
   debtChartsInstances.push(new Chart(simCanvas.getContext('2d'),{
    type:'line',
    data:{labels,datasets:[
     {label:'Atual (%)',data:fut.map(m=>Number(m.comprometimento_sem_operacao_pct)),borderColor:'#64748b',borderDash:[3,3],tension:.2,pointRadius:2},
     {label:'Com este crédito (%)',data:fut.map(m=>Number(m.comprometimento_com_operacao_pct)),borderColor:'#0052e0',backgroundColor:'#0052e022',fill:true,tension:.2,pointRadius:3},
     {label:'Alerta 40%',data:fut.map(()=>40),borderColor:'#c7382b',borderDash:[4,4],pointRadius:0,borderWidth:1.5}
    ]},
    options:{responsive:true,maintainAspectRatio:false,animation:false,plugins:{legend:{labels:{boxWidth:10,font:{size:9}}}},scales:{x:{ticks:{font:{size:9}}},y:{beginAtZero:true,suggestedMax:55,ticks:{font:{size:9}}}}}
   }));
  }
  return;
 }
 if(state.screen!=='debtCharts'||!state.debtEvolution)return;
 const meses=state.debtEvolution.meses||[];
 const labels=meses.map(m=>m.competencia.split('-').reverse().join('/'));
 const totalCanvas=$('#debt-total-chart'),pctCanvas=$('#debt-pct-chart');
 if(totalCanvas){
  debtChartsInstances.push(new Chart(totalCanvas.getContext('2d'),{
   type:'bar',
   data:{labels,datasets:[{label:'Dívida (R$)',data:meses.map(m=>Number(m.divida_total)),backgroundColor:'#0052e0',borderRadius:4}]},
   options:{responsive:true,maintainAspectRatio:false,animation:false,plugins:{legend:{display:false}},scales:{x:{ticks:{font:{size:9}}},y:{beginAtZero:true,ticks:{font:{size:9}}}}}
  }));
 }
 if(pctCanvas){
  debtChartsInstances.push(new Chart(pctCanvas.getContext('2d'),{
   type:'line',
   data:{labels,datasets:[
    {label:'Comprometimento (%)',data:meses.map(m=>Number(m.comprometimento_pct)),borderColor:'#0052e0',backgroundColor:'#0052e022',fill:true,tension:.25,pointRadius:3},
    {label:'Alerta 40%',data:meses.map(()=>40),borderColor:'#c7382b',borderDash:[4,4],pointRadius:0,borderWidth:1.5}
   ]},
   options:{responsive:true,maintainAspectRatio:false,animation:false,plugins:{legend:{labels:{boxWidth:10,font:{size:9}}}},scales:{x:{ticks:{font:{size:9}}},y:{beginAtZero:true,suggestedMax:55,ticks:{font:{size:9}}}}}
  }));
 }
}
function syncWebModeUI(){
  const isWeb=state.viewMode==='web';
  $('#workspace').classList.toggle('is-web-mode',isWeb);
  $('.simulator').hidden=isWeb;
  $('#web-simulator').hidden=!isWeb;
  $('#mode-mobile').classList.toggle('is-active',!isWeb);
  $('#mode-mobile').setAttribute('aria-pressed',String(!isWeb));
  $('#mode-web').classList.toggle('is-active',isWeb);
  $('#mode-web').setAttribute('aria-pressed',String(isWeb));
  paintFlow();
}
function renderWebPortal(){
  const root=$('#web-simulator');
  if(!root)return;
  const w=state.web;
  const refDate=esc((state.demoDate||'2027-07-01').slice(0,10).split('-').reverse().join('/'));
  const actionBar=w.view==='detail'
    ? `<div class="web-client-bar"><button type="button" class="web-back-btn" data-web-back>← Trocar cliente</button><button type="button" class="web-refresh-btn" data-web-refresh>Atualizar ficha</button></div>`
    : '';
  const headerBar=`
    <div class="web-header-bar">
      <div class="web-title-wrap">
        <h2 class="panel-heading"><svg class="ui-icon" aria-hidden="true"><use href="#icon-monitor"/></svg>atendimento web</h2>
        <span class="web-channel-pill">Técnico Bancário · Rede de Agências (GECEL)</span>
        <span class="web-date-pill">Data ref.: ${refDate}</span>
      </div>
      ${actionBar}
    </div>`;
  if(w.view!=='detail'){
    const cards=(state.clients||[]).map(c=>`
      <button type="button" class="web-select-card" data-web-client="${c.id_cliente}">
        <div class="web-select-head">
          <span class="web-select-avatar">${esc(initials(c))}</span>
          <div><strong>${esc(c.nome_completo)}</strong><small>Cliente #${c.id_cliente} · ${esc(c.status_cadastro||'ATIVO')}</small></div>
        </div>
        <div class="web-select-meta">
          <div>CPF (fictício): <strong>${esc(c.cpf||'—')}</strong></div>
          <div>E-mail: ${esc(c.email||'—')}</div>
        </div>
        <span class="web-select-cta">Iniciar atendimento →</span>
      </button>`).join('');
    root.innerHTML=`
      ${headerBar}
      <div class="web-body">
        <div class="web-select-wrap">
          <div class="web-select-intro">
            <h3>Selecione um cliente para iniciar o atendimento</h3>
            <p>Escolha um dos clientes cadastrados abaixo para carregar a visão 360º (dados pessoais, vínculo CLT/Servidor, saldos, endividamento Res. 601, Open Finance/SCR e preferências Res. 602/603). Nenhuma consulta financeira foi disparada ainda.</p>
          </div>
          <div class="web-select-grid">${cards}</div>
        </div>
      </div>`;
    return;
  }
  if(w.loading||!w.person){
    root.innerHTML=`${headerBar}<div class="web-body"><div class="web-card"><p>Carregando visão 360º do cliente nas APIs do Banestes…</p></div></div>`;
    return;
  }
  const person=w.person,prof=w.prof,accounts=w.accounts||[],painel=w.painel,gold=painel?.resumo_gold,fontes=painel?.fontes;
  const activeAuths=new Set((w.auths?.ativas||[]).map(a=>a.servico_externo));
  const totalBalance=accounts.reduce((acc,a)=>acc+Number(a.saldo_atual||0),0);
  const compPct=Number(gold?.comprometimento_renda_pct||0);
  const vuln=gold?.flag_vulnerabilidade||'BAIXA';
  const vulnClass=vuln==='ALTA'?'is-danger':vuln==='MODERADA'?'is-warn':'is-on';
  const kpiCompClass=compPct>=40||vuln==='ALTA'?'is-danger':'is-ok';

  const sourceBadge=(label,enabled,detail)=>`<div class="web-source-item"><div><strong>${esc(label)}</strong><small style="display:block;font-size:10.5px;color:#52637d">${esc(detail)}</small></div><span class="web-pill ${enabled?'is-on':'is-off'}">${enabled?'Habilitado ✓':'Não autorizado'}</span></div>`;
  const ofEnabled=Boolean(fontes?.open_finance?.conectado||activeAuths.has('OPEN_FINANCE'));
  const scrEnabled=Boolean(fontes?.scr?.conectado||activeAuths.has('SCR'));
  const fgtsEnabled=activeAuths.has('CAIXA_FGTS');
  const irEnabled=activeAuths.has('RECEITA_IRPF');

  const accountsHTML=accounts.length?accounts.map(a=>`
    <div class="web-list-row">
      <div><strong>${esc(a.tipo_conta)} · Conta ${esc(a.numero_conta)}</strong><small>Agência ${esc(a.numero_agencia)} · Status ${esc(a.status_conta)}</small></div>
      <strong>${money(a.saldo_atual)}</strong>
    </div>`).join(''):'<p class="hint">Cliente sem conta bancária ativa.</p>';

  const alertsHTML=(painel?.alertas_risco||[]).length?(painel.alertas_risco.map(a=>callout(`${a.mensagem} (${a.artigo})`,a.severidade==='ALTA'?'error':'warning')).join('')):'<div class="callout">Nenhum alerta crítico de endividamento ativo no momento.</div>';
  const debtsHTML=(painel?.obrigacoes||[]).length?(painel.obrigacoes.map(o=>`
    <div class="web-list-row">
      <div>
        <strong>${esc(o.instituicao)} · ${esc(obligationTypeLabels[o.tipo_obrigacao]||o.tipo_obrigacao)}</strong>
        <small>${esc(o.codigo_modalidade.replaceAll('_',' '))}${o.duplicata_removida?' · Consolidado (Open Finance + SCR)':''} · A vencer ${money(o.valor_vincendo)} · Vencido ${money(o.valor_vencido)}</small>
      </div>
      <div style="text-align:right"><strong>${money(o.saldo_devedor_nominal)}</strong><small>Parcela: ${money(o.parcela_mensal)}</small></div>
    </div>`).join('')):'<p class="hint">Nenhuma obrigação financeira encontrada nas fontes autorizadas.</p>';

  const prefsItems=w.prefs?.itens||[];
  const prefsHTML=prefsItems.map(p=>{
    const cls=p.status==='AUTORIZADA'?'is-on':p.status==='REVOGADA'||p.status==='RECUSADA'?'is-danger':'is-off';
    const extra=p.tipo_oferta==='CREDITO_NO_PIX'&&p.autorizada?(w.prefs.credito_no_pix_em_carencia?' (Carência 24h)':' (Liberado)'):'';
    return `<span class="web-pref-chip"><span>${esc(p.nome)}${esc(extra)}</span><span class="web-pill ${cls}">${esc(offerStatusLabels[p.status]||p.status)}</span></span>`;
  }).join('');

  let subpanelHTML='';
  if(w.subtab==='cards'&&w.cards){
    subpanelHTML=`<div class="web-subpanel"><strong>Cartões de Crédito (${w.cards.length})</strong><div class="web-list" style="margin-top:6px">${w.cards.length?w.cards.map(c=>`<div class="web-list-row"><div><strong>${esc(c.bandeira)} final ${esc(c.ultimos_digitos)}</strong><small>Status: ${esc(c.status_cartao)}</small></div><div><strong>Disp.: ${money(c.limite_disponivel)}</strong><small>Total: ${money(c.limite_total)}</small></div></div>`).join(''):'Nenhum cartão cadastrado.'}</div></div>`;
  }else if(w.subtab==='loans'&&w.loans){
    subpanelHTML=`<div class="web-subpanel"><strong>Contratos de Empréstimo (${w.loans.length})</strong><div class="web-list" style="margin-top:6px">${w.loans.length?w.loans.map(l=>`<div class="web-list-row"><div><strong>${esc(modalityNameMap[l.codigo_modalidade]||'Empréstimo')} #${l.id_emprestimo} ${loanBadge(l.status_emprestimo)}</strong><small>${l.quantidade_parcelas}x de ${money(l.valor_parcela)}</small></div><strong>${money(l.valor_liberado)}</strong></div>`).join(''):'Nenhum contrato cadastrado.'}</div></div>`;
  }else if(w.subtab==='pixCredits'&&w.pixCredits){
    subpanelHTML=`<div class="web-subpanel"><strong>Operações Pix no Cartão (${w.pixCredits.length})</strong><div class="web-list" style="margin-top:6px">${w.pixCredits.length?w.pixCredits.map(op=>`<div class="web-list-row"><div><strong>${esc(op.nome_recebedor)} · ${money(op.valor_total)}</strong><small>${esc(op.bandeira)} final ${esc(op.ultimos_digitos)} · Status: ${esc(op.status_credito)}</small></div><small>E2E: ${esc(op.codigo_e2e_pix.slice(0,18))}…</small></div>`).join(''):'Nenhuma operação de Pix no cartão nesta sessão.'}</div></div>`;
  }

  let offerOutHTML='';
  if(w.offerResult){
    const o=w.offerResult;
    offerOutHTML=`<div class="web-subpanel"><span class="audit-badge ${esc(o.decisao)}">${esc(o.decisao)}</span><strong>Canal AGENCIA · ${esc((o.tipo_oferta||'').replaceAll('_',' '))}</strong><p style="margin:6px 0 0">${esc(o.motivo)}</p></div>`;
  }

  let simOutHTML='';
  if(w.simResult){
    const s=w.simResult.simulacao;
    const recClass=s.recomendacao==='BLOQUEADO_RISCO'?'is-danger':s.recomendacao==='ALERTA_SUITABILITY'?'is-warn':'is-on';
    simOutHTML=`<div class="web-subpanel"><strong>Simulação Agência (Res. 601)</strong> <span class="web-pill ${recClass}">${esc(s.recomendacao)}</span><div class="web-kv" style="margin-top:8px"><div><small>Parcela estimada</small><strong>${money(s.valor_parcela)} (${s.quantidade_parcelas}x)</strong></div><div><small>Comprometimento</small><strong>${esc(s.comprometimento_atual_pct.replace('.',','))}% → ${esc(s.comprometimento_projetado_pct.replace('.',','))}%</strong></div><div><small>Capacidade residual</small><strong>${money(s.capacidade_mensal_residual)}</strong></div><div><small>Parcela máx. segura</small><strong>${money(s.parcela_maxima_segura)}</strong></div></div></div>`;
  }

  const sf=state.debtSimForm||{codigo_modalidade:'CREDITO_PESSOAL',valor_solicitado:'5000.00',quantidade_parcelas:12};
  root.innerHTML=`
    ${headerBar}
    <div class="web-body">
      <div class="web-kpi-strip">
        <div class="web-kpi"><small>Saldo total em conta</small><strong>${money(totalBalance)}</strong><span>${accounts.length} conta(s) ativa(s)</span></div>
        <div class="web-kpi"><small>Renda mensal</small><strong>${prof?money(prof.salario_mensal):'—'}</strong><span>${prof?esc(vinculoLabels[prof.tipo_vinculo]||prof.tipo_vinculo):'Não informado'}</span></div>
        <div class="web-kpi ${kpiCompClass}"><small>Comprometimento (Res. 601)</small><strong>${esc((gold?.comprometimento_renda_pct||'0.00').replace('.',','))}%</strong><span>Vulnerabilidade: ${esc(vuln)} · Teto alerta 40%</span></div>
        <div class="web-kpi"><small>Dívida consolidada</small><strong>${money(gold?.divida_total_consolidada||0)}</strong><span>Parcela: ${money(gold?.parcela_mensal_consolidada||0)} · Residual: ${money(gold?.capacidade_mensal_residual||0)}</span></div>
      </div>

      <div class="web-grid">
        <article class="web-card">
          <h3>Dados Pessoais &amp; Perfil Profissional <span class="web-pill is-on">${esc(person.status_cadastro)}</span></h3>
          <div class="web-kv">
            <div><small>Cliente</small><strong>${esc(person.nome_completo)}</strong></div>
            <div><small>CPF (fictício)</small><strong>${esc(person.cpf)}</strong></div>
            <div><small>E-mail</small><strong>${esc(person.email)}</strong></div>
            <div><small>Nascimento</small><strong>${bankDate(person.data_nascimento)}</strong></div>
            <div><small>Vínculo (CLT / Servidor)</small><strong>${prof?esc(vinculoLabels[prof.tipo_vinculo]||prof.tipo_vinculo):'Não informado'}</strong></div>
            <div><small>Cargo / Empregador</small><strong>${prof?esc(`${prof.cargo} · ${prof.empregador}`):'—'}</strong></div>
            <div><small>Domicílio salarial</small><strong>${prof?(prof.banco_recebimento_salario==='BANESTES'?'Banestes':'Outro banco'):'—'}</strong></div>
            <div><small>Admissão</small><strong>${prof?bankDate(prof.data_admissao):'—'}</strong></div>
          </div>
        </article>

        <article class="web-card">
          <h3>Contas &amp; Saldos</h3>
          <div class="web-list">${accountsHTML}</div>
        </article>

        <article class="web-card is-full">
          <h3>Situação de Endividamento (Res. 601) &amp; Fontes Externas <span class="web-pill ${vulnClass}">Vulnerabilidade: ${esc(vuln)}</span></h3>
          <div class="web-source-grid">
            ${sourceBadge('Open Finance (Bacen)',ofEnabled,ofEnabled?'Compartilhamento ativo · posição de hoje':'Cliente não autorizou compartilhamento')}
            ${sourceBadge('SCR (Banco Central)',scrEnabled,scrEnabled?'Consulta ativa · fim do mês anterior':'Cliente não autorizou consulta SCR')}
            ${sourceBadge('Caixa Econômica (FGTS)',fgtsEnabled,fgtsEnabled?'Autorizado para consulta FGTS':'Sem autorização ativa')}
            ${sourceBadge('Receita Federal (IRPF)',irEnabled,irEnabled?'Autorizado para consulta IR':'Sem autorização ativa')}
          </div>
          ${alertsHTML}
          <div class="web-list" style="margin-top:10px">${debtsHTML}</div>
        </article>

        <article class="web-card is-full">
          <h3>Preferências de Ofertas (Res. 602 / 603) <span class="web-pill ${w.prefs?.pendente_configuracao_inicial?'is-warn':'is-on'}">${w.prefs?.pendente_configuracao_inicial?'Pendente escolha inicial':'Configurado'}</span></h3>
          <div class="web-prefs-grid">${prefsHTML}</div>
        </article>

        <article class="web-card is-full">
          <h3>Ações Assistidas do Técnico Bancário (Sob Demanda)</h3>
          <div class="web-tools-row">
            <button type="button" class="web-tool-btn" data-web-load="cards">Consultar Cartões</button>
            <button type="button" class="web-tool-btn" data-web-load="loans">Consultar Empréstimos</button>
            <button type="button" class="web-tool-btn" data-web-load="pixCredits">Consultar Pix no Cartão</button>
            <button type="button" class="web-tool-btn" data-web-offer="CREDITO_PESSOAL" data-web-offer-amount="5000.00">Ofertar Crédito Pessoal (Agência)</button>
            <button type="button" class="web-tool-btn" data-web-offer="CONSIGNADO" data-web-offer-amount="5000.00">Ofertar Consignado (Agência)</button>
            <button type="button" class="web-tool-btn is-reneg" data-web-offer="RENEGOCIACAO_SEM_DINHEIRO_NOVO" data-web-offer-amount="0.00">Ofertar Renegociação (sem dinheiro novo)</button>
          </div>
          ${subpanelHTML}
          ${offerOutHTML}
          <form class="web-sim-form" data-form="web-debt-sim">
            <label>Modalidade (Simulador 601)<select name="modality"><option value="CREDITO_PESSOAL" ${sf.codigo_modalidade==='CREDITO_PESSOAL'?'selected':''}>Crédito Pessoal</option><option value="FINANCIAMENTO_VEICULOS_BENS" ${sf.codigo_modalidade==='FINANCIAMENTO_VEICULOS_BENS'?'selected':''}>Financiamento de Veículos/Bens</option><option value="SAQUE_FGTS" ${sf.codigo_modalidade==='SAQUE_FGTS'?'selected':''}>Saque FGTS</option><option value="CONSIGNADO" ${sf.codigo_modalidade==='CONSIGNADO'?'selected':''}>Consignado</option></select></label>
            <label>Valor (R$)<input name="amount" type="number" min="100" max="9999999" step="0.01" value="${esc(sf.valor_solicitado)}" required></label>
            <label>Parcelas<input name="installments" type="number" min="1" max="120" value="${esc(sf.quantidade_parcelas)}" required></label>
            <button type="submit">Simular na Agência</button>
          </form>
          ${simOutHTML}
        </article>
      </div>
    </div>`;
}
function showWebClientPicker(){
  closeInspector();
  state.web={view:'select',loading:false,clientId:null,person:null,prof:null,accounts:[],painel:null,auths:null,prefs:null,subtab:null,cards:null,loans:null,pixCredits:null,simResult:null,offerResult:null};
  renderWebPortal();
  localFlow('Atendimento Web · Selecionar cliente');
}
async function openWebClient(clientId){
  const target=state.clients.find(c=>c.id_cliente===clientId)||state.clients[0];
  if(!target)return;
  state.client=target.id_cliente;
  state.person=target;
  state.web={view:'detail',loading:true,clientId:target.id_cliente,person:null,prof:null,accounts:[],painel:null,auths:null,prefs:null,subtab:null,cards:null,loans:null,pixCredits:null,simResult:null,offerResult:null};
  renderWebPortal();
  state.busy=true;
  beginFlow('HTTP',{action:`Atendimento Web · ${target.nome_completo}`});
  try{
    const id=target.id_cliente;
    const pRes=await api(`api/v1/clientes/${id}`);
    const profRes=await api(`api/v1/clientes/${id}/dados-profissionais`);
    const accRes=await api(`api/v1/clientes/${id}/contas`);
    const painelRes=await api(`api/v1/capacidades/painel-dividas/${id}?consumidor=REDE_AGENCIAS_WEB`);
    const authRes=await api(`api/v1/clientes/${id}/autorizacoes-externas`);
    const prefRes=await api(`api/v1/clientes/${id}/preferencias-ofertas`);
    if(state.web.clientId!==id)return;
    state.web={
      ...state.web,
      view:'detail',
      loading:false,
      person:pRes.ok?pRes.data:target,
      prof:profRes.ok?profRes.data:null,
      accounts:accRes.ok?(accRes.data.itens||[]):[],
      painel:painelRes.ok?painelRes.data:null,
      auths:authRes.ok?authRes.data:null,
      prefs:prefRes.ok?prefRes.data:null,
    };
    renderWebPortal();
  }finally{state.busy=false;}
}
async function setViewMode(mode){
  const next=mode==='web'?'web':'mobile';
  if(state.viewMode===next){if(next==='web')showWebClientPicker();return;}
  closeInspector();
  state.viewMode=next;
  syncWebModeUI();
  if(next==='web'){showWebClientPicker();}
  else{render();localFlow('Modo Simulador Mobile');}
}

function render(){
 destroyDebtCharts();
 if(state.screen!=='desktop')state.lastBanestes=state.screen;
 $('#phone').classList.toggle('dark',['login','desktop'].includes(state.screen));
 $('#screen').innerHTML=screens[state.screen]()+consentModalHTML()+offerConsentModalHTML()+accountsModalHTML();$('#screen').scrollTop=0;
 $('#home-menu').hidden=state.screen!=='home'||!!state.pendingConsent||!!state.offerConsentModal||!!state.offerSavedNotice||!!state.accountsModal;queueJSONLayout();
 mountDebtCharts();
 if(state.viewMode==='web')renderWebPortal();
}
const screens={
 login(){return `<section class="login-screen" style="background-image:url('${assets.login}')"><div class="login-top"><img src="${assets.logo}" alt="Banestes"></div><div class="login-card"><div class="avatar">${esc(initials())}</div><div class="login-details"><strong>Olá, ${esc(state.person.nome_completo)}</strong><small>Cliente demonstrativo<br>Dados 100% fictícios</small></div><div class="login-actions">${button('enter','Entrar','')}${button('clients','Trocar','')}</div></div><div class="login-footer">${button('clients','⇄ Alterar cliente','')}</div></section>`;},
 desktop(){const now=new Date();return `<section class="desktop-screen" style="background-image:url('${assets.desktop}')"><div class="desktop-clock">${now.toLocaleTimeString('pt-BR',{hour:'2-digit',minute:'2-digit'})}</div><div class="desktop-date">${esc(now.toLocaleDateString('pt-BR',{day:'numeric',month:'long'}))}</div><div class="desktop-apps"><button data-action="banestes"><img src="${assets.banestes}" alt="">Banestes</button></div></section>`;},
 clients(){return page('Alterar cliente',`<h3>Escolha seu cliente</h3>${state.clients.map(p=>`<button class="account-option" data-client="${p.id_cliente}"><span class="avatar">${esc(initials(p))}</span><span><strong>${esc(p.nome_completo)}</strong><small>Cadastro fictício</small></span></button>`).join('')}`);},
 accounts(){return page('Minhas contas',state.accounts.length?state.accounts.map(a=>`<button class="account-option" data-account="${a.id_conta}"><span><strong>${esc(a.tipo_conta)} · ${esc(a.numero_conta)}</strong><small>${money(a.saldo_atual)} · Agência ${esc(a.numero_agencia)}</small></span></button>`).join(''):callout('Este cliente não possui conta. Seus cartões e empréstimos continuam disponíveis.'));},
 home(){const a=account(),shortcuts=[['statement','▤','Extrato'],['pix','◇','Pix'],['cards','▯','Cartões'],['loans','▥','Empréstimos'],['preferences','★','Preferências'],['accounts','⇄','Minhas contas']],eyeIcon=`<svg class="ui-icon" aria-hidden="true"><use href="#icon-${state.hiddenBalance?'eye-off':'eye'}"/></svg>`,bellIcon=`<svg class="ui-icon" aria-hidden="true"><use href="#icon-bell"/></svg>`;return `<section class="home-screen"><header class="home-top"><div class="avatar">${esc(initials())}</div><div class="identity"><strong>${esc(state.person.nome_completo)}</strong><small>${a?'Ag '+esc(a.numero_agencia)+' · Conta '+esc(a.numero_conta):'Cliente sem conta'}</small></div><button class="home-bell" data-action="notifications" aria-label="Notificações">${bellIcon}${state.unreadNotifications?`<span class="bell-badge" data-bell-badge>${state.unreadNotifications}</span>`:''}</button><button data-action="logout" aria-label="Sair">⇥</button></header><div class="balance"><small>${a?esc(a.tipo_conta):'Seus produtos'}</small><div><strong>${a?(state.hiddenBalance?'R$ •••••':money(a.saldo_atual)):'Sem conta'}</strong><button data-action="eye" aria-label="${state.hiddenBalance?'Exibir saldo':'Ocultar saldo'}" aria-pressed="${state.hiddenBalance?'true':'false'}">${eyeIcon}</button></div></div><nav class="quick-actions">${shortcuts.map(([act,icon,label])=>`<button data-action="${act}" ${!a&&['statement','pix'].includes(act)?'disabled':''}><i aria-hidden="true">${icon}</i><span>${label}</span></button>`).join('')}</nav><button class="debt-banner" data-action="debt-panel"><small>RESOLUÇÃO BCB Nº 601</small><strong>Painel de Dívidas</strong><span>Consolide obrigações, gráficos e alertas (Res. 601).</span><b aria-hidden="true">↗</b></button>${!a?callout('Consulte cartões e empréstimos mesmo sem uma conta bancária.'):''}</section>`;},
 notifications(){
   const list=state.notifications||[];
   const body=list.length?list.map(n=>`<article class="contract-item"><strong>${esc(n.titulo)}${n.decisao==='ALERTAR'?' <span class="flag MODERADA">Atenção</span>':''}</strong><p>${esc(n.mensagem)}</p><small>${new Date(n.criada_em).toLocaleString('pt-BR')}</small></article>`).join(''):callout('Nenhuma oferta ativa recebida no momento. Gerencie o que deseja receber em Preferências de Ofertas.');
   return page('Notificações',`${body}${button('preferences','Gerenciar Preferências de Ofertas','secondary')}`);
 },
 menu(){return page('Menu',`<h3>Operações básicas</h3>${[['home','Início'],['profile','Meu perfil'],['preferences','Preferências de Ofertas'],['debt-panel','Painel de Dívidas'],['authorizations','Autorizações externas'],['accounts','Minhas contas'],['statement','Extrato'],['pix','Pix'],['cards','Cartões e limites'],['loans','Empréstimos e parcelas']].map(([a,t])=>`<button class="menu-row" data-action="${a}"><span>${t}</span><b>›</b></button>`).join('')}`);},
 debtPanel(){
   const d=state.debtPanel;if(!d)return page('Painel de Dívidas','<p>Carregando painel…</p>');
   const g=d.resumo_gold,f=d.fontes,pct=Number(g.comprometimento_renda_pct||0);
   const fillClass=pct>=40?'is-danger':pct>30?'is-warn':'';
   const alertsHTML=(d.alertas_risco||[]).map(a=>callout(`${a.mensagem} (${a.artigo})`,'error')).join('');
   const srcRow=(name,sub,ok,code)=>`<div class="source-row"><div><strong>${esc(name)}</strong><small>${esc(sub)}</small></div>${ok?'<span class="source-ok">Conectado ✓</span>':`<button type="button" class="source-connect" data-connect-source="${esc(code)}">Conectar</button>`}</div>`;
   return page('Painel de Dívidas',`
     <h3>Resumo consolidado</h3>
     <div class="debt-kpi-grid">
       <div class="debt-kpi"><small>Dívida total</small><strong>${money(g.divida_total_consolidada)}</strong><small>Vencido: ${money(g.total_vencido)}</small></div>
       <div class="debt-kpi ${g.alerta_40_pct?'is-danger':'is-ok'}"><small>Comprometimento</small><strong>${esc(g.comprometimento_renda_pct.replace('.',','))}%</strong><small>Vulnerab.: ${esc(g.flag_vulnerabilidade)}</small></div>
       <div class="debt-kpi"><small>Parcela mensal</small><strong>${money(g.parcela_mensal_consolidada)}</strong><small>Renda: ${money(g.salario_mensal)}</small></div>
       <div class="debt-kpi"><small>Capacidade residual</small><strong>${money(g.capacidade_mensal_residual)}</strong><small>A vencer: ${money(g.total_vincendo)}</small></div>
     </div>
     <div class="debt-meter"><div class="debt-meter-bar"><div class="debt-meter-fill ${fillClass}" style="width:${Math.min(100,Math.max(0,pct))}%"></div><div class="debt-meter-mark" title="Limite alerta 40%"></div></div><div class="debt-meter-legend"><span>0%</span><span>Alerta BCB: 40%</span><span>100%</span></div></div>
     ${alertsHTML}
     <h3>Fontes conectadas</h3>
     ${srcRow('Banestes','Suas dívidas nesta instituição',true,'')}
     ${srcRow('Open Finance','Dados atualizados de outros bancos',f.open_finance_autorizado,'OPEN_FINANCE')}
     ${srcRow('SCR (Banco Central)','Resumo de crédito do mês anterior',f.scr_autorizado,'SCR')}
     <div class="modality-list">
       <button type="button" class="menu-row" data-action="debt-details"><span>Detalhamento e filtros (${d.obrigacoes.length})</span><b>›</b></button>
       <button type="button" class="menu-row" data-action="debt-charts"><span>Gráficos de evolução</span><b>›</b></button>
       <button type="button" class="menu-row" data-action="debt-simulator"><span>Simular novo crédito</span><b>›</b></button>
     </div>
     ${hint('Gerencie ou cancele suas autorizações em Menu → Autorizações externas.')}`);
 },
 debtDetails(){
   const d=state.debtPanel;if(!d)return page('Detalhamento','<p>Volte ao Painel de Dívidas.</p>');
   const insts=d.filtros_disponiveis?.instituicoes||[],mods=d.filtros_disponiveis?.modalidades||[];
   const list=(d.obrigacoes||[]).filter(o=>(!state.debtFilterInst||o.instituicao===state.debtFilterInst)&&(!state.debtFilterMod||o.codigo_modalidade===state.debtFilterMod));
   const cards=list.length?list.map(o=>`
     <article class="contract-item">
       <strong>${esc(o.instituicao)} · ${esc(obligationTypeLabels[o.tipo_obrigacao]||o.tipo_obrigacao)}</strong>
       <small>Modalidade: ${esc(o.codigo_modalidade.replaceAll('_',' '))}</small>
       ${o.duplicata_removida?'<span class="badge-new">Consolidado (Open Finance + SCR)</span>':''}
       <p>Saldo nominal: <strong>${money(o.saldo_devedor_nominal)}</strong> · Parcela: <strong>${money(o.parcela_mensal)}</strong></p>
       <small>A vencer: ${money(o.valor_vincendo)} · Vencido: ${money(o.valor_vencido)} · ${o.parcelas_vincendas} parc. vincendas</small>
       <small>${esc(criterioLabels[o.criterio_apuracao]||o.criterio_apuracao)} (${bankDate(o.data_base)})</small>
     </article>`).join(''):callout('Nenhuma obrigação corresponde aos filtros selecionados.');
   return page('Detalhamento e filtros',`
     <div class="debt-filters">
       <label>Instituição<select name="debt_filter_inst"><option value="">Todas (${insts.length})</option>${insts.map(i=>`<option value="${esc(i)}" ${state.debtFilterInst===i?'selected':''}>${esc(i)}</option>`).join('')}</select></label>
       <label>Modalidade<select name="debt_filter_mod"><option value="">Todas (${mods.length})</option>${mods.map(m=>`<option value="${esc(m)}" ${state.debtFilterMod===m?'selected':''}>${esc(m.replaceAll('_',' '))}</option>`).join('')}</select></label>
     </div>
     ${cards}`);
 },
 debtCharts(){
   const ev=state.debtEvolution;if(!ev)return page('Gráficos de evolução','<p>Carregando série histórica…</p>');
   return page('Gráficos de evolução',`
     <div class="chart-card"><h3>Evolução da dívida consolidada (R$)</h3><div class="chart-box"><canvas id="debt-total-chart"></canvas></div></div>
     <div class="chart-card"><h3>Comprometimento mensal (%) · Alerta 40%</h3><div class="chart-box"><canvas id="debt-pct-chart"></canvas></div></div>
     ${hint('Evolução dos últimos 6 meses com marcação de alerta em 40% da renda.')}`);
 },
 debtSimulator(){
   const f=state.debtSimForm||{codigo_modalidade:'CREDITO_PESSOAL',valor_solicitado:'5000.00',quantidade_parcelas:12};
   const mods=offerCatalog.filter(o=>o.norma_referencia==='BCB_602');
   const res=state.debtSimResult;
   let resultHTML='';
   if(res){
     const s=res.simulacao,ratePct=(Number(s.taxa_juros_mensal)*100).toFixed(2).replace('.',',');
     const alertsHTML=(res.alertas_risco||[]).map(a=>callout(a.mensagem,a.severidade==='ALTA'?'error':'')).join('');
     const statusNote=s.recomendacao==='BLOQUEADO_RISCO'
       ? callout('Atenção: esta simulação ultrapassa o limite seguro para sua renda atual. Parcela máxima sugerida: '+money(s.parcela_maxima_segura)+'.','error')
       : (s.recomendacao==='ALERTA_SUITABILITY'
         ? callout('Confira os alertas acima antes de decidir se esta modalidade é a melhor para você.')
         : callout('Simulação dentro da sua capacidade mensal de pagamento.','success'));
     resultHTML=`
       <hr class="divider">
       <h3>Resultado da simulação</h3>
       <div class="debt-kpi-grid">
         <div class="debt-kpi"><small>Parcela estimada</small><strong>${money(s.valor_parcela)}</strong><small>Taxa ${ratePct}% a.m. · ${s.quantidade_parcelas}x</small></div>
         <div class="debt-kpi"><small>Peso da nova parcela</small><strong>${esc(s.percentual_nova_parcela_pct.replace('.',','))}%</strong><small>${s.desconto_direto_fgts?'Desconto no saldo FGTS':'da sua renda mensal'}</small></div>
         <div class="debt-kpi ${s.alerta_40_pct_projetado?'is-danger':'is-ok'}"><small>Comprometimento</small><strong>${esc(s.comprometimento_atual_pct.replace('.',','))}% → ${esc(s.comprometimento_projetado_pct.replace('.',','))}%</strong><small>Alerta a partir de 40%</small></div>
         <div class="debt-kpi ${Number(s.capacidade_mensal_residual)<600?'is-danger':''}"><small>Renda mensal livre</small><strong>${money(s.capacidade_mensal_residual)}</strong><small>Total a pagar: ${money(s.valor_total_pagar)}</small></div>
       </div>
       ${alertsHTML}
       ${statusNote}
       <div class="chart-card"><h3>Projeção dos próximos 6 meses (%)</h3><div class="chart-box"><canvas id="sim-future-chart"></canvas></div></div>
       <div class="offer-group">
         <label class="offer-check"><input type="checkbox" name="debt_sim_ack" ${state.debtSimAck?'checked':''}><span>Li e estou ciente dos custos, do comprometimento da minha renda e dos alertas desta simulação.</span></label>
         ${state.debtSimAck?callout('Ciência formal confirmada para esta simulação.','success'):''}
       </div>`;
   }
   return page('Simular crédito',`
     <p class="hint">Simule o valor das parcelas e veja como um novo crédito impacta seu orçamento antes de contratar.</p>
     <form data-form="debt-sim">
       <label>Modalidade<select name="modality">${mods.map(m=>`<option value="${esc(m.tipo_oferta)}" ${f.codigo_modalidade===m.tipo_oferta?'selected':''}>${esc(m.nome)}</option>`).join('')}</select></label>
       <label>Valor desejado (R$)<input name="amount" type="number" min="100" max="9999999" step="0.01" value="${esc(f.valor_solicitado)}" required></label>
       <label>Quantidade de parcelas<input name="installments" type="number" min="1" max="360" step="1" value="${esc(f.quantidade_parcelas)}" required></label>
       ${button('','Simular custos e impacto','primary','type="submit"')}
     </form>
     ${resultHTML}`);
 },
 preferences(){
   const data=state.offerPrefs||{itens:[],historico:[]};
   const rowHTML=o=>`<label class="offer-check"><input type="checkbox" name="offer" value="${esc(o.tipo_oferta)}" ${o.autorizada?'checked':''}><span><strong>${esc(o.nome)}</strong><small>Status: ${esc(offerStatusLabels[o.status_atual]||o.status_atual)}${o.carencia_ate?(o.em_carencia?' · Em carência 24h até '+bankDate(o.carencia_ate):' · Carência 24h cumprida ('+bankDate(o.carencia_ate)+')'):''}</small></span></label>`;
   const items602=data.itens.filter(o=>o.norma_referencia==='BCB_602').map(rowHTML).join('');
   const items603=data.itens.filter(o=>o.norma_referencia==='BCB_603').map(rowHTML).join('');
   const histHTML=data.historico.length?data.historico.map(h=>`
     <article class="contract-item">
       <strong>${esc(h.nome)} · ${esc(offerStatusLabels[h.acao]||h.acao)}</strong>
       <small>${esc(h.norma_referencia.replace('_',' '))} · ${new Date(h.ocorrido_em).toLocaleString('pt-BR')}</small>
       ${h.carencia_ate?`<small>Carência 24h (Res. 603): liberado em ${bankDate(h.carencia_ate)}</small>`:''}
       <small>Retenção até ${bankDate(h.retencao_ate)} · Protocolo ${esc(h.evidencia_id.slice(0,8))} · SHA-256 ${esc(h.hash_sha256.slice(0,12))}…</small>
     </article>`).join(''):'<p>Nenhum registro de consentimento de ofertas ainda.</p>';
   return page('Preferências de Ofertas',`<p class="hint">Escolha individualmente quais ofertas deseja receber (Res. BCB nº 602 e 603). Desmarcar uma oferta autorizada grava revogação imutável.</p><form data-form="save-preferences"><div class="offer-group"><h3>Ofertas de crédito (Res. BCB nº 602)</h3>${items602}</div><div class="offer-group is-pix"><h3>Crédito na iniciação do Pix (Res. BCB nº 603)</h3>${items603}</div><button type="submit" class="primary">Salvar alterações</button></form><hr class="divider"><h3>Histórico auditável (5 anos)</h3>${histHTML}`);
 },
 profile(){
   const p=state.profile;
   return page('Meu perfil',`
     <h3>Dados profissionais</h3>
     ${p?`<article class="contract-item">
       <strong>${esc(vinculoLabels[p.tipo_vinculo]||p.tipo_vinculo)}</strong>
       <small>${esc(p.empresa_orgao)}</small>
       <small>${esc(p.cargo_ocupacao)}</small>
       <p>Salário mensal: <strong>${money(p.salario_mensal)}</strong></p>
       <small>Banco de recebimento do salário: ${esc(p.banco_recebimento_salario)}</small>
       ${p.data_admissao?`<small>Admissão em ${bankDate(p.data_admissao)}</small>`:''}
     </article>`:'<p>Dados profissionais não cadastrados.</p>'}
     ${hint('Dados de serviços externos (Caixa FGTS e Receita Federal) são consultados somente quando necessários e com sua autorização.')}`);
 },
 authorizations(){
   const data=state.authorizations||{ativas:[],historico:[]};
   const activeHTML=data.ativas.length?data.ativas.map(a=>`
     <article class="contract-item">
       <strong>${esc(a.titulo)}</strong>
       <small>Órgão externo: ${esc(a.entidade)} · Termo ${esc(a.versao_termo)}</small>
       <small>Autorizado em ${new Date(a.ocorrido_em).toLocaleString('pt-BR')}</small>
       <small>IP: ${esc(a.ip_origem)} · Protocolo ${esc(a.evidencia_id.slice(0,8))}</small>
       <button type="button" class="danger-button" data-revoke="${esc(a.servico_externo)}">Revogar autorização</button>
     </article>`).join(''):callout('Nenhuma autorização externa ativa no momento.');
   const histHTML=data.historico.length?data.historico.map(h=>`
     <article class="contract-item">
       <strong>${esc(h.entidade)} · ${h.acao==='CONCEDIDA'?'Autorizada':'Revogada'}</strong>
       <small>${new Date(h.ocorrido_em).toLocaleString('pt-BR')} · Retenção até ${bankDate(h.retencao_ate)}</small>
       <small>Protocolo ${esc(h.evidencia_id.slice(0,8))} · SHA-256 ${esc(h.hash_sha256.slice(0,12))}…</small>
     </article>`).join(''):'<p>Nenhum registro de auditoria nesta sessão.</p>';
   return page('Autorizações externas',`<h3>Autorizações ativas</h3>${activeHTML}<hr class="divider"><h3>Histórico auditável (5 anos)</h3>${histHTML}`);
 },
 statement(){return page('Extrato',`<h3>${money(state.statement.saldo_atual)}</h3>${hint('Saldo atual · conta '+account().numero_conta)}${state.statement.itens.map(t=>`<article class="contract-item"><strong>${t.natureza==='CREDITO'?'+':'−'} ${money(t.valor)}</strong><small>${esc(t.descricao)}</small><small>${new Date(t.ocorrida_em).toLocaleString('pt-BR')} · Saldo ${money(t.saldo_apos_operacao)}</small></article>`).join('')}`);},
 pix(){const targets=pixCatalog.filter(k=>k.client!==state.client);return page('Pix',`<h3>Para quem você quer enviar?</h3><form data-form="lookup"><label>Chave Pix fictícia<select name="key">${targets.map(k=>`<option value="${esc(k.key)}">${esc(k.key)}</option>`).join('')}</select></label><label>Valor (R$)<input name="amount" type="number" min="0.01" max="9999999999999.99" step="0.01" value="25.00" required></label>${button('','Conferir destinatário','primary','type="submit"')}</form>${button('pix-credits','Meus Pix no cartão','secondary')}${button('keys','Minhas chaves Pix','secondary')}`);},
 pixCredits(){
   const statusMap={ATIVO:'Ativo',ESTORNADO_PARCIAL:'Estornado (parcial)',ESTORNADO_TOTAL:'Estornado (total)'};
   const list=state.pixCredits||[];
   const body=list.length?list.map(op=>`<article class="contract-item"><strong>${money(op.valor_original)} → ${esc(op.nome_recebedor)} <span class="loan-status" data-status="${op.status_credito==='ESTORNADO_TOTAL'?'QUITADO':'APROVADO'}">${esc(statusMap[op.status_credito]||op.status_credito)}</span></strong><small>${esc(op.bandeira)} final ${esc(op.ultimos_digitos)} · ${new Date(op.criado_em).toLocaleString('pt-BR')}</small>${op.status_credito!=='ATIVO'?`<small>Devolvido: ${money(op.valor_devolvido)} · Encargos cobrados: R$ 0,00</small>`:''}${op.status_credito!=='ESTORNADO_TOTAL'?`<button type="button" class="danger-button" data-refund-pix="${esc(op.codigo_e2e_pix)}">Solicitar devolução (estorno)</button>`:''}</article>`).join(''):callout('Nenhum Pix pago com cartão de crédito encontrado.');
   return page('Meus Pix no cartão',`${body}${hint('Em caso de devolução do Pix (voluntária ou MED), o limite do cartão é recomposto sem encargos adicionais.')}`);
 },
 recipient(){
   const a=account();
   const inGrace=Boolean(state.query?.credito_no_pix_autorizado&&state.query?.credito_no_pix_em_carencia);
   const card=state.query?.credito_no_pix_liberado?state.query.cartao_credito_disponivel:null;
   if(!card&&state.pixPaymentMethod==='CARTAO_CREDITO')state.pixPaymentMethod='SALDO_CONTA';
   const graceBanner=inGrace?`<div class="callout warning" data-pix-carencia="true">Cartão de crédito no Pix em carência obrigatória de 24h (Res. 603). Liberado a partir de <strong>${bankDate(state.query.carencia_ate)}</strong>.</div>`:'';
   const cardOption=card?`<label class="pay-option" data-pix-credit-option="true"><input type="radio" name="pix_pay" value="CARTAO_CREDITO" ${state.pixPaymentMethod==='CARTAO_CREDITO'?'checked':''}><span><strong>Cartão de crédito (limite no Pix)</strong><small>${esc(card.bandeira)} final ${esc(card.ultimos_digitos)} · Disponível ${money(card.limite_disponivel)} · Res. 603</small></span></label>`:'';
   return page('Confirmar Pix',`<h3>É para esta pessoa?</h3><div class="recipient-card"><strong>${esc(state.query.destinatario.nome_completo)}</strong><small>Conta ${state.query.id_conta_destino} · Banco demonstrativo</small><strong>${money(state.pixAmount)}</strong></div><h3>Forma de pagamento</h3><div class="pay-options"><label class="pay-option"><input type="radio" name="pix_pay" value="SALDO_CONTA" ${state.pixPaymentMethod!=='CARTAO_CREDITO'?'checked':''}><span><strong>Saldo da conta</strong><small>Disponível: ${money(a?.saldo_atual)}</small></span></label>${cardOption}</div>${graceBanner}${hint(card?'Cartão de crédito liberado após carência de 24h (Res. BCB nº 603).':inGrace?'Enquanto a carência de 24h estiver ativa, use o saldo da conta.':'Pagamento com saldo da conta. Confira o destinatário antes de confirmar.')}${button('transfer','Sim, confirmar Pix')}${button('pix','Conferir a chave','secondary')}`);
 },
 cards(){return page('Cartões e limites',state.cards.length?state.cards.map(c=>`<article class="contract-item"><strong>${esc(c.bandeira)} · final ${esc(c.ultimos_digitos)}</strong><small>Limite total: ${money(c.limite_total)}</small><p>Disponível: <strong>${money(c.limite_disponivel)}</strong></p><small>${esc(c.status_cartao)}</small></article>`).join(''):'<p>Nenhum cartão cadastrado.</p>');},
 loans(){
   const modalities=(state.modalities||[]).map(m=>`
     <button type="button" class="menu-row modality-row" data-open-modality="${esc(m.codigo)}">
       <span class="modality-info">
         <span class="modality-title">${esc(m.nome)}</span>
       </span>
       <b>›</b>
     </button>`).join('');
   return page('Empréstimos',`<h3>Modalidades de crédito</h3><div class="modality-list">${modalities}</div><div class="modality-list"><button class="menu-row" data-action="contracts"><span>Meus contratos</span><b>›</b></button></div>`);
 },
 modality(){
   const d=state.modalityDetail;if(!d)return page('Modalidade','<p>Selecione uma modalidade.</p>');
   const statusIR={A_RECEBER:'A receber',PAGA:'Paga',MALHA_FINA:'Malha fina'};
   let extra='';
   if(d.codigo==='SAQUE_FGTS'){
     const f=d.dados_externos?.fgts;
     const fgtsCard=f?.possui_fgts&&f.fgts?`<article class="contract-item"><strong>Saldo disponível: ${money(f.fgts.saldo_disponivel)}</strong><small>Saldo total: ${money(f.fgts.saldo_total)}</small><small>Saque-Aniversário: ${f.fgts.saque_aniversario_ativo?'Ativo':'Inativo'}</small></article>`:callout('Sem conta FGTS vinculada a este perfil.');
     let simBlock='';
     if(d.elegivel){
       const ff=state.fgtsForm||{valor_solicitado:'1000.00',quantidade_parcelas:2};
       let simOut='';
       if(state.fgtsSim){
         const sf=state.fgtsSim.simulacao_fgts;
         const alertsHTML=(state.fgtsSim.alertas_risco||[]).map(a=>callout(a.mensagem,a.severidade==='ALTA'?'error':'')).join('');
         const schedHTML=(sf.cronograma_anual||[]).map(p=>`<article class="contract-item"><strong>Parcela anual ${p.numero_parcela} · ${money(p.valor_total)}</strong><small>Desconto previsto no FGTS em ${bankDate(p.data_vencimento)}</small><small>Principal ${money(p.valor_principal)} · Juros ${money(p.valor_juros)}</small></article>`).join('');
         simOut=`
           <hr class="divider">
           <h3>Simulação Saque FGTS</h3>
           <div class="debt-kpi-grid">
             <div class="debt-kpi is-ok"><small>Cai na sua conta</small><strong>${money(sf.valor_solicitado)}</strong><small>Taxa 1,79% a.m.</small></div>
             <div class="debt-kpi"><small>Bloqueio na Caixa</small><strong>${money(sf.valor_total_bloqueio_fgts)}</strong><small>Juros: ${money(sf.total_juros)}</small></div>
             <div class="debt-kpi"><small>FGTS restante</small><strong>${money(sf.saldo_fgts_restante_estimado)}</strong><small>Sem débito na conta</small></div>
             <div class="debt-kpi"><small>Parcelas anuais</small><strong>${sf.quantidade_parcelas_anuais}x</strong><small>Desconto no aniversário</small></div>
           </div>
           ${alertsHTML}
           ${schedHTML}
           ${!state.account?callout('Selecione ou possua uma conta ativa para receber o valor do Saque FGTS.','error'):''}
           <div class="offer-group">
             <label class="offer-check"><input type="checkbox" name="fgts_ack" ${state.fgtsAck?'checked':''}><span>Li e concordo com o bloqueio do saldo FGTS na Caixa e estou ciente dos custos e alertas.</span></label>
           </div>
           ${button('contract-fgts','Contratar Saque FGTS','primary',(!state.fgtsAck||!state.account)?'disabled':'')}`;
       }
       simBlock=`
         <h3>Simular antecipação</h3>
         <form data-form="fgts-sim">
           <label>Valor que deseja receber (R$)<input name="amount" type="number" min="100" max="9999999" step="0.01" value="${esc(ff.valor_solicitado)}" required></label>
           <label>Parcelas anuais (anos antecipados)<select name="years"><option value="1" ${ff.quantidade_parcelas===1?'selected':''}>1 ano</option><option value="2" ${ff.quantidade_parcelas===2?'selected':''}>2 anos</option><option value="3" ${ff.quantidade_parcelas===3?'selected':''}>3 anos</option></select></label>
           ${button('','Simular Saque FGTS','primary','type="submit"')}
         </form>
         ${simOut}`;
     }
     extra=`<h3>Saldo FGTS (Caixa)</h3>${fgtsCard}${simBlock}`;
   }else if(d.codigo==='FINANCIAMENTO_VEICULOS_BENS'){
     const vf=state.veicForm||{valor_bem:'30000.00',valor_entrada:'6000.00',quantidade_parcelas:48};
     let simOut='';
     if(state.veicSim){
       const sv=state.veicSim.simulacao_veiculos,sp=state.veicSim.painel_dividas?.simulacao||{};
       const alertsHTML=(state.veicSim.alertas_risco||[]).map(a=>callout(a.mensagem,a.severidade==='ALTA'?'error':'warning')).join('');
       const actionHTML=state.veicSim.pode_contratar?`
         ${!state.account?callout('Selecione ou possua uma conta ativa para contratar o financiamento.','error'):''}
         <div class="offer-group">
           <label class="offer-check"><input type="checkbox" name="veic_ack" ${state.veicAck?'checked':''}><span>Li e estou ciente dos custos, do comprometimento mensal (${esc(sp.comprometimento_projetado_pct||'0.00')}%) e da alienação fiduciária do bem.</span></label>
         </div>
         ${button('contract-veic','Contratar financiamento','primary',(!state.veicAck||!state.account)?'disabled':'')}`:
         callout(state.veicSim.motivo_bloqueio||'Contratação indisponível para o comprometimento atual.','error');
       simOut=`
         <hr class="divider">
         <h3>Simulação do financiamento</h3>
         <div class="debt-kpi-grid">
           <div class="debt-kpi is-ok"><small>Valor financiado</small><strong>${money(sv.valor_financiado)}</strong><small>Entrada ${esc(sv.percentual_entrada_pct.replace('.',','))}% · LTV ${esc(sv.ltv_pct.replace('.',','))}%</small></div>
           <div class="debt-kpi"><small>Parcela mensal</small><strong>${money(sv.valor_parcela)}</strong><small>${sv.quantidade_parcelas}x · 1,45% a.m.</small></div>
           <div class="debt-kpi ${sp.alerta_40_pct_projetado?'is-danger':'is-ok'}"><small>Comprometimento</small><strong>${esc((sp.comprometimento_atual_pct||'0.00').replace('.',','))}% → ${esc((sp.comprometimento_projetado_pct||'0.00').replace('.',','))}%</strong><small>Parcela máx. segura: ${money(sp.parcela_maxima_segura)}</small></div>
           <div class="debt-kpi"><small>Total a pagar</small><strong>${money(sv.valor_total_pagar)}</strong><small>CET aprox. ${esc(sv.cet_anual_estimado_pct.replace('.',','))}% a.a.</small></div>
         </div>
         ${alertsHTML}
         ${actionHTML}`;
     }
     extra=`
       <h3>Simular financiamento</h3>
       <form data-form="veic-sim">
         <label>Valor do veículo/bem (R$)<input name="bem" type="number" min="5000" max="500000" step="0.01" value="${esc(vf.valor_bem)}" required></label>
         <label>Valor da entrada (mín. 20% — R$)<input name="entrada" type="number" min="0" max="499999" step="0.01" value="${esc(vf.valor_entrada)}" required></label>
         <label>Quantidade de parcelas (6 a 60)<input name="installments" type="number" min="6" max="60" step="1" value="${esc(vf.quantidade_parcelas)}" required></label>
         ${button('','Simular financiamento','primary','type="submit"')}
       </form>
       ${simOut}`;
   }else if(d.codigo==='ANTECIPACAO_CREDITO'){
     const dec=d.detalhes?.decimo_terceiro,irDet=d.detalhes?.restituicao_ir,ir=d.dados_externos?.restituicao_ir;
     extra=`<h3>Antecipação do 13º Salário</h3><article class="contract-item"><strong>${dec?.elegivel?'Elegível':'Indisponível'}</strong>${dec?.elegivel?`<small>Direito estimado: ${dec.avos_13}/12 avos · Teto estimado (70%): ${money(dec.teto_estimado)}</small>`:`<small>${esc(dec?.motivo_indisponibilidade||'')}</small>`}</article><h3>Restituição IR (Receita Federal)</h3>${ir?.possui_restituicao&&ir.restituicao?`<article class="contract-item"><strong>${money(ir.restituicao.valor_restituicao)} · Exercício ${esc(ir.restituicao.ano_exercicio)}</strong><small>Banco de destino: ${esc(ir.restituicao.banco_destino_restituicao)} · Lote: ${esc(statusIR[ir.restituicao.status_lote]||ir.restituicao.status_lote)}</small><small>${irDet?.elegivel?'Elegível · Teto estimado (70%): '+money(irDet.teto_estimado):esc(irDet?.motivo_indisponibilidade||'')}</small></article>`:callout('Sem restituição de IR cadastrada.')}`;
   }
   return page(d.nome,`<h3>${esc(d.nome)} ${d.condicao_diferenciada?'<small class="badge-new">Condição diferenciada</small>':''}</h3><p>${esc(d.descricao)}</p>${d.elegivel?callout('Modalidade elegível para o seu perfil.','success'):callout('Indisponível para o seu perfil: '+(d.motivo_indisponibilidade||'critério não atendido.'),'error')}${extra}${['SAQUE_FGTS','FINANCIAMENTO_VEICULOS_BENS'].includes(d.codigo)?'':hint('Simulação e contratação desta modalidade serão definidas na etapa específica.')}`);
 },
 veicSuccess(){
   const c=state.veicContract;if(!c)return page('Financiamento','<p>Nenhuma contratação recente.</p>');
   const l=c.emprestimo,sv=c.simulacao_veiculos;
   return page('Financiamento contratado',`
     <div class="result-icon">✓</div>
     <h3>Financiamento aprovado e liberado!</h3>
     ${callout(money(l.valor_liberado)+' liberados · Novo saldo: '+money(c.saldo_conta_atual),'success')}
     <article class="contract-item">
       <strong>${esc(sv.nome_modalidade)} #${l.id_emprestimo}</strong>
       <small>Bem: ${money(sv.valor_bem)} · Entrada: ${money(sv.valor_entrada)} (${esc(sv.percentual_entrada_pct.replace('.',','))}%)</small>
       <small>${l.quantidade_parcelas} parcelas mensais de ${money(l.valor_parcela)} · Garantia: ${esc(sv.garantia)}</small>
     </article>
     <button class="primary" data-loan="${l.id_emprestimo}">Visualizar parcelas</button>
     ${button('statement','Ver extrato','secondary')}
     ${button('home','Voltar ao início','secondary')}`);
 },
 fgtsSuccess(){
   const c=state.fgtsContract;if(!c)return page('Saque FGTS','<p>Nenhuma contratação recente.</p>');
   const l=c.emprestimo,b=c.bloqueio_caixa;
   return page('Saque FGTS contratado',`
     <div class="result-icon">✓</div>
     <h3>Valor creditado na sua conta!</h3>
     ${callout(money(l.valor_liberado)+' creditados na sua conta · Novo saldo: '+money(c.saldo_conta_atual),'success')}
     <article class="contract-item">
       <strong>Bloqueio confirmado na Caixa</strong>
       <small>Valor bloqueado: ${money(b.valor_bloqueado)}</small>
       <small>Saldo FGTS disponível restante: ${money(b.saldo_disponivel_restante)}</small>
       <small>Contrato #${l.id_emprestimo} · ${l.quantidade_parcelas} parcela(s) anual(is)</small>
     </article>
     <button class="primary" data-loan="${l.id_emprestimo}">Visualizar parcelas</button>
     ${button('statement','Ver extrato','secondary')}
     ${button('home','Voltar ao início','secondary')}`);
 },
 contracts(){
   return page('Meus contratos',state.loans.length?state.loans.map(l=>`
     <article class="contract-item">
       <strong>${esc(modalityNameMap[l.codigo_modalidade]||'Empréstimo')} #${l.id_emprestimo} ${loanBadge(l.status_emprestimo)}</strong>
       <small>Valor liberado ${money(l.valor_liberado)}</small>
       <small>${l.quantidade_parcelas} parcelas de ${money(l.valor_parcela)}</small>
       <small>${l.id_conta_destino===null?'Sem conta de destino':'Conta de destino '+l.id_conta_destino}</small>
       <button data-loan="${l.id_emprestimo}">Visualizar parcelas ›</button>
     </article>`).join(''):'<p>Nenhum empréstimo cadastrado.</p>');
 },
 installments(){
   return page('Parcelas do empréstimo',state.parcels.map(p=>`
     <article class="contract-item">
       <strong>Parcela ${p.numero_parcela} · ${money(p.valor_total)} ${loanBadge(p.status_parcela)}</strong>
       <small>Vencimento em ${bankDate(p.data_vencimento)}</small>
       ${p.pago_em?`<small>Pago em ${bankDate(p.pago_em)} · ${money(p.valor_pago)}</small>`:''}
       <small>Principal ${money(p.valor_principal)} · Juros ${money(p.valor_juros)}</small>
     </article>`).join(''));
 },
 keys(){return page('Minhas chaves Pix',state.keys.length?state.keys.map(k=>`<article class="contract-item"><strong>${esc(k.tipo_chave)}</strong><p>${esc(k.valor_chave)}</p><small>${k.ativa?'Ativa':'Inativa'}</small></article>`).join(''):'<p>Nenhuma chave cadastrada nesta conta.</p>');},
 success(){return page('Operação concluída',`<div class="result-icon">✓</div><h3>${esc(state.successTitle)}</h3>${callout(state.successText,'success')}${button('statement','Ver extrato','secondary')}${button('home','Voltar ao início')}`);}
};
function hasAccount(){if(state.account)return true;toast('Selecione uma conta para esta operação.',true);return false;}
function updateBalance(value){const a=account();if(a)a.saldo_atual=value;if(state.selectedAccount&&state.selectedAccount.id_conta===state.account)state.selectedAccount.saldo_atual=value;}
async function listProducts(kind){const r=await api(`api/v1/clientes/${state.client}/${kind==='cards'?'cartoes':'emprestimos'}`);if(r.ok){state[kind]=r.data.itens;go(kind);}}
const actions={
 back,clients:()=>go('clients'),menu:()=>go('menu'),
 accounts:async()=>{const r=await api(`api/v1/clientes/${state.client}/contas`);if(r.ok){state.accounts=r.data.itens;state.stack=[];state.screen='home';state.accountsModal=true;render();}},
 'close-accounts-modal':()=>{state.accountsModal=false;render();},
 'debt-panel':async()=>{const r=await api(`api/v1/capacidades/painel-dividas/${state.client}?consumidor=APP_PF_BANESTES`);if(r.ok){state.debtPanel=r.data;state.debtFilterInst='';state.debtFilterMod='';go('debtPanel');}},
 'debt-details':()=>go('debtDetails'),
 'debt-charts':async()=>{const r=await api(`api/v1/capacidades/painel-dividas/${state.client}/evolucao?consumidor=APP_PF_BANESTES`);if(r.ok){state.debtEvolution=r.data;go('debtCharts');}},
 'debt-simulator':()=>{state.debtSimResult=null;state.debtSimAck=false;go('debtSimulator');},
 home:()=>{state.stack=[];state.accountsModal=false;go('home',false);},eye:()=>{state.hiddenBalance=!state.hiddenBalance;render();},
 banestes:()=>go(state.lastBanestes||'login',false),logout:()=>{state.stack=[];state.accountsModal=false;go('login',false);},
 enter:async()=>{const r=await api('api/v1/sessao/entrar','POST',{id_cliente:state.client});if(r.ok){state.person=r.data.cliente;state.selectedAccount=r.data.conta_selecionada||null;state.accounts=r.data.contas||[];state.account=r.data.id_conta_selecionada;state.offerConsentModal=Boolean(r.data.preferencias_ofertas_pendentes);state.offerSavedNotice=false;state.accountsModal=false;state.stack=[];go('home',false);}},
 'dismiss-offer-modal':()=>{state.offerConsentModal=false;render();},
 'close-offer-saved':()=>{state.offerSavedNotice=false;render();},
 'decline-all-offers':async()=>{const escolhas=offerCatalog.map(o=>({tipo_oferta:o.tipo_oferta,autorizada:false}));const r=await api(`api/v1/clientes/${state.client}/preferencias-ofertas`,'POST',{escolhas});if(r.ok){state.offerPrefs=r.data;state.offerConsentModal=false;state.offerSavedNotice=true;render();}},
 preferences:async()=>{const r=await api(`api/v1/clientes/${state.client}/preferencias-ofertas`);if(r.ok){state.offerPrefs=r.data;go('preferences');}},
 notifications:async()=>{const r=await api(`api/v1/clientes/${state.client}/notificacoes-ofertas?marcar_lidas=true`);if(r.ok){state.notifications=r.data.itens||[];state.unreadNotifications=0;go('notifications');}},
 profile:async()=>{const p=await api(`api/v1/clientes/${state.client}/dados-profissionais`);state.profile=p.ok?p.data:null;go('profile');},
 authorizations:async()=>{const r=await api(`api/v1/clientes/${state.client}/autorizacoes-externas`);if(r.ok){state.authorizations=r.data;go('authorizations');}},
 statement:async()=>{if(!hasAccount())return;const r=await api(`api/v1/contas/${state.account}/extrato`);if(r.ok){state.statement=r.data;updateBalance(r.data.saldo_atual);go('statement');}},
 pix:()=>{if(hasAccount())go('pix');},cards:()=>listProducts('cards'),
 loans:async()=>{const m=await api('api/v1/modalidades-emprestimo');if(m.ok){state.modalities=m.data.itens;go('loans');}},
 contracts:async()=>{const r=await api(`api/v1/clientes/${state.client}/emprestimos`);if(r.ok){state.loans=r.data.itens;go('contracts');}},
 'cancel-consent':()=>{state.pendingConsent=null;render();},
 'confirm-consent':async()=>{const pending=state.pendingConsent;if(!pending)return;const r=await api(`api/v1/clientes/${state.client}/autorizacoes-externas`,'POST',{servico_externo:pending.servico});if(r.ok){state.pendingConsent=null;if(pending.returnTo==='debtPanel'){const p=await api(`api/v1/capacidades/painel-dividas/${state.client}?consumidor=APP_PF_BANESTES`);if(p.ok){state.debtPanel=p.data;render();}}else{await openModality(pending.codigo);}}},
 'contract-fgts':async()=>{if(state.busy||!state.fgtsAck||!state.account||!state.fgtsSim)return;state.busy=true;renderBusy(true);try{const sf=state.fgtsSim.simulacao_fgts;const r=await api(`api/v1/clientes/${state.client}/saque-fgts/contratar`,'POST',{id_conta_destino:state.account,valor_solicitado:sf.valor_solicitado,quantidade_parcelas:sf.quantidade_parcelas_anuais,ciente_condicoes:true});if(r.ok){state.fgtsContract=r.data;state.fgtsSim=null;state.fgtsAck=false;updateBalance(r.data.saldo_conta_atual);go('fgtsSuccess');}}finally{state.busy=false;renderBusy(false);}},
 'contract-veic':async()=>{if(state.busy||!state.veicAck||!state.account||!state.veicSim||!state.veicSim.pode_contratar)return;state.busy=true;renderBusy(true);try{const sv=state.veicSim.simulacao_veiculos;const r=await api(`api/v1/clientes/${state.client}/financiamento-veiculos/contratar`,'POST',{id_conta_destino:state.account,valor_bem:sv.valor_bem,valor_entrada:sv.valor_entrada,quantidade_parcelas:sv.quantidade_parcelas,ciente_condicoes:true});if(r.ok){state.veicContract=r.data;state.veicSim=null;state.veicAck=false;updateBalance(r.data.saldo_conta_atual);go('veicSuccess');}}finally{state.busy=false;renderBusy(false);}},
 keys:async()=>{const r=await api(`api/v1/contas/${state.account}/chaves-pix`);if(r.ok){state.keys=r.data.itens;go('keys');}},
 'pix-credits':async()=>{const r=await api(`api/v1/clientes/${state.client}/pix-credito`);if(r.ok){state.pixCredits=r.data.itens||[];go('pixCredits');}},
 transfer:async()=>{if(state.busy)return;state.busy=true;renderBusy(true);try{const payload={id_conta_origem:state.account,chave_pix_destino:state.pixKey,id_conta_destino_confirmada:state.query.id_conta_destino,valor:state.pixAmount,confirmo_destinatario:true,forma_pagamento:state.pixPaymentMethod};if(state.pixPaymentMethod==='CARTAO_CREDITO'&&state.query?.cartao_credito_disponivel)payload.id_cartao=state.query.cartao_credito_disponivel.id_cartao;const r=await api('api/v1/pix/transferencias','POST',payload);if(r.ok){updateBalance(r.data.saldo_origem);if(r.data.forma_pagamento==='CARTAO_CREDITO'){state.successTitle='Pix no cartão confirmado';state.successText=money(state.pixAmount)+' enviados a '+state.query.destinatario.nome_completo+' · Limite disponível: '+money(r.data.cartao.limite_disponivel);}else{state.successTitle='Pix confirmado';state.successText=money(state.pixAmount)+' enviados a '+state.query.destinatario.nome_completo;}go('success');}}finally{state.busy=false;renderBusy(false);}}
};
async function openModality(codigo){
 const r=await api(`api/v1/clientes/${state.client}/modalidades-emprestimo/${codigo}/elegibilidade`);
 if(r.ok){state.pendingConsent=null;state.modalityDetail=r.data;state.fgtsSim=null;state.fgtsAck=false;state.veicSim=null;state.veicAck=false;go('modality');}
 else if(r.status===403&&r.body?.erro?.codigo==='AUTORIZACAO_EXTERNA_NECESSARIA'&&modalityExternalService[codigo]){
   state.pendingConsent={servico:modalityExternalService[codigo],codigo};render();
 }
}
function renderBusy(value){$$('#screen button[type=submit],#screen [data-action=transfer]').forEach(b=>b.disabled=value);}
function amount(input){const text=input.value;if(!/^\d+(\.\d{1,2})?$/.test(text))throw new Error('Informe até duas casas decimais.');const [a,b='']=text.split('.');return a+'.'+b.padEnd(2,'0');}
document.addEventListener('click',event=>{const target=event.target.closest('#phone button');if(target&&!state.busy&&!['eye','dismiss-offer-modal','close-offer-saved','close-accounts-modal'].includes(target.dataset.action))localFlow(target.getAttribute('aria-label')||target.textContent.trim());},{capture:true});
document.addEventListener('click',async event=>{const target=event.target.closest('button');if(!target||state.busy)return;try{
 if(target.dataset.simMode){await setViewMode(target.dataset.simMode);}
 else if(target.dataset.diagramTab){setDiagramTab(target.dataset.diagramTab);}
 else if(target.dataset.mapDomain){state.diagram.domain=target.dataset.mapDomain;renderTopologyMap();}
 else if(target.id==='map-only-active'){state.diagram.onlyActive=!state.diagram.onlyActive;renderTopologyMap();}
 else if(target.id==='map-clear-selection'){state.diagram.selectedEndpoint=null;state.diagram.selectedTable=null;renderTopologyMap();}
 else if(target.dataset.mapEndpoint){
   const epId=target.dataset.mapEndpoint;
   state.diagram.selectedEndpoint=epId;state.diagram.selectedTable=null;renderTopologyMap();
   const topo=state.diagram.topology;
   const live=getActiveTopologyState();
   const liveHit=live.activeEndpoints.get(epId);
   if(liveHit){inspectCallById(liveHit.call.call_id,target);}
   else{
     const histHit=state.history.find(h=>matchTopologyId({metodo:h.method,endpoint:h.path},topo)===epId);
     if(histHit){showHTTP(histHit.path,histHit.method,histHit.request,histHit.response,histHit.status,histHit.elapsed,histHit);openFlowCallPopup(target);}
     else{
       const all=[...(topo?.endpoints_internos||[]),...(topo?.endpoints_externos||[])];
       const ep=all.find(e=>e.id===epId);
       if(ep)openTopologyEndpointModal(ep,target);
     }
   }
 }
 else if(target.dataset.mapTable){
   const tb=target.dataset.mapTable;
   state.diagram.selectedTable=state.diagram.selectedTable===tb?null:tb;
   state.diagram.selectedEndpoint=null;
   renderTopologyMap();
 }
 else if(target.hasAttribute('data-open-api-doc')){await openEndpointDocumentation(target);}
 else if(target.hasAttribute('data-web-back')){showWebClientPicker();}
 else if(target.dataset.webClient){await openWebClient(Number(target.dataset.webClient));}
 else if(target.hasAttribute('data-web-refresh')){await openWebClient(state.client);}
 else if(target.dataset.webLoad){
   state.busy=true;
   const kind=target.dataset.webLoad;
   beginFlow('HTTP',{action:`Atendimento Web · ${target.textContent.trim()}`});
   try{
     const url=kind==='cards'?`api/v1/clientes/${state.client}/cartoes`:kind==='loans'?`api/v1/clientes/${state.client}/emprestimos`:`api/v1/clientes/${state.client}/pix-credito`;
     const r=await api(url);
     if(r.ok){state.web[kind]=r.data.itens||[];state.web.subtab=kind;renderWebPortal();}
   }finally{state.busy=false;}
 }
 else if(target.dataset.webOffer){
   state.busy=true;
   beginFlow('HTTP',{action:`Oferta Assistida Agência · ${target.textContent.trim()}`});
   try{
     const r=await api('api/v1/ofertas/disparar','POST',{id_cliente:state.client,tipo_oferta:target.dataset.webOffer,valor_dinheiro_novo:target.dataset.webOfferAmount||'0.00',canal:'AGENCIA'});
     state.web.offerResult=r.data||{decisao:'SUPRIMIR',tipo_oferta:target.dataset.webOffer,motivo:r.body?.erro?.mensagem||'Oferta suprimida conforme Res. BCB nº 602.'};
     renderWebPortal();
   }finally{state.busy=false;}
 }
 else if(target.dataset.action&&actions[target.dataset.action])await actions[target.dataset.action]();
 else if(target.dataset.connectSource){state.pendingConsent={servico:target.dataset.connectSource,returnTo:'debtPanel'};render();}
 else if(target.dataset.openModality)await openModality(target.dataset.openModality);
 else if(target.dataset.revoke){const r=await api(`api/v1/clientes/${state.client}/autorizacoes-externas/${target.dataset.revoke}/revogar`,'POST');if(r.ok){const list=await api(`api/v1/clientes/${state.client}/autorizacoes-externas`,'GET',null,null,true);if(list.ok){state.authorizations=list.data;render();}}}
 else if(target.dataset.client)selectClient(state.clients.find(p=>p.id_cliente===Number(target.dataset.client)));
 else if(target.dataset.account){const r=await api(`api/v1/contas/${target.dataset.account}`);if(r.ok){state.account=r.data.id_conta;state.selectedAccount=r.data;const existing=state.accounts.find(a=>a.id_conta===state.account);if(existing)Object.assign(existing,r.data);state.accountsModal=false;go('home',false);}}
 else if(target.dataset.loan){const r=await api(`api/v1/emprestimos/${target.dataset.loan}/parcelas`);if(r.ok){state.parcels=r.data.itens;go('installments');}}
 else if(target.dataset.refundPix){
   state.busy=true;
   try{
     const r=await api('api/v1/pix/devolucoes','POST',{codigo_e2e_pix:target.dataset.refundPix,motivo:'DEVOLUCAO_VOLUNTARIA'});
     if(r.ok){
       const list=await api(`api/v1/clientes/${state.client}/pix-credito`,'GET',null,null,true);
       if(list.ok)state.pixCredits=list.data.itens||[];
       render();
       toast(`Devolução concluída! Limite do cartão recomposto para ${money(r.data.cartao.limite_disponivel)}.`,true);
     }
   }finally{state.busy=false;}
 }
 else if(target.dataset.history!==undefined)selectHistory(Number(target.dataset.history));
 else if(target.dataset.expandJson)openJSON(target.dataset.expandJson,target);
 else if(target.dataset.dispatchOffer){
   state.busy=true;
   localFlow('Disparar oferta: '+target.textContent.trim());
   try{
     const r=await api('api/v1/ofertas/disparar','POST',{id_cliente:state.client,tipo_oferta:target.dataset.dispatchOffer,valor_dinheiro_novo:target.dataset.dispatchAmount||'0.00',canal:'APP_BANESTES'});
     if(r.ok&&r.data?.notificacao){
       state.notifications=[r.data.notificacao,...(state.notifications||[])];
       state.unreadNotifications=(state.unreadNotifications||0)+1;
       if(state.screen==='home'||state.screen==='notifications')render();
       toast(`${r.data.decisao==='ALERTAR'?'Oferta entregue com alerta':'Oferta entregue'} no sino do app!`,true);
     }else{
       const msg=r.body?.erro?.mensagem||r.data?.motivo||'Oferta suprimida conforme Res. BCB nº 602.';
       toast(`Oferta SUPRIMIDA (Res. 602): ${msg}`);
     }
   }finally{state.busy=false;}
 }
 else if(target.dataset.tool==='offer-audit'){
   $('.tools').removeAttribute('open');
   const r=await api('api/v1/ofertas/auditoria','GET',null,null,true);
   if(!r.ok)return;
   const rows=(r.data.itens||[]).map(item=>`<div class="dialog-row"><strong><span class="audit-badge ${esc(item.decisao)}">${esc(item.decisao)}</span>${esc(item.nome_completo)} · ${esc(item.tipo_oferta.replaceAll('_',' '))}</strong><p>${esc(item.motivo)}</p><small>Vulnerabilidade: ${esc(item.flag_vulnerabilidade)} · Fit: ${esc(item.fit_produto)} · Comprometimento: ${esc(item.comprometimento_pct)}% · Dinheiro novo: ${money(item.valor_dinheiro_novo)} · Retenção 5 anos até ${bankDate(item.retencao_ate)} · Protocolo ${esc(item.evidencia_id.slice(0,8))} · SHA-256 ${esc(item.hash_sha256.slice(0,12))}…</small></div>`).join('')||'<p>Nenhum disparo de oferta registrado ainda nesta sessão.</p>';
   $('#tool-dialog').classList.remove('is-compact');
   $('#dialog-title').textContent='Log Auditável de Ofertas (Guarda de 5 anos · Res. 602)';
   $('#dialog-content').innerHTML=`<p class="hint">Política: ${esc(r.data.politica_retencao)} · Registros imutáveis (append-only) de ofertas permitidas, alertadas e suprimidas.</p>${rows}`;
   $('#tool-dialog').showModal();
 }
 else if(target.dataset.tool==='advance-24h'){
   $('.tools').removeAttribute('open');
   state.busy=true;
   try{
     const r=await api('api/v1/demo/relogio/avancar','POST',{horas:24},null,true);
     if(!r.ok)return;
     syncPhoneDate(r.data.data_referencia);
     toast(`Data simulada avançada para ${r.data.data_referencia.slice(0,10).split('-').reverse().join('/')} (+24h).`);
     if(state.viewMode==='web'){
       if(state.web.view==='detail')await openWebClient(state.client);
       else renderWebPortal();
     }else if(state.screen==='recipient'&&state.pixKey){
       const q=await api('api/v1/pix/consultas','POST',{chave_pix:state.pixKey},null,true);
       if(q.ok){state.query=q.data;render();}
     }else if(state.screen==='preferences'){
       const p=await api(`api/v1/clientes/${state.client}/preferencias-ofertas`,'GET',null,null,true);
       if(p.ok){state.offerPrefs=p.data;render();}
     }
   }finally{state.busy=false;}
 }
 else if(target.dataset.tool==='reset'){$('.tools').removeAttribute('open');$('#tool-dialog').classList.add('is-compact');$('#dialog-title').textContent='Resetar Demo';$('#dialog-content').innerHTML='<p>Restaurar os dados fictícios iniciais? O extrato atual será substituído.</p><button class="primary" data-reset>Confirmar reinício</button>';$('#tool-dialog').showModal();}
 else if(target.hasAttribute('data-reset')){
   state.busy=true;
   try{
     const r=await api('api/v1/demo/reset','POST',{confirmar:true},null,true);
     if(!r.ok)return;
     state.session=uuid();cancelFlowPolling();clearSessionHistory();clearXray();clearFlow();
     $('#tool-dialog').close();
     await loadClients();
     if(state.viewMode==='web')showWebClientPicker();
   }finally{state.busy=false;}
 }
 }catch(error){console.error(error);toast(error.message,true);}});
document.addEventListener('change',event=>{
 if(event.target.name==='pix_pay'){state.pixPaymentMethod=event.target.value;}
 else if(event.target.name==='debt_filter_inst'){state.debtFilterInst=event.target.value;render();}
 else if(event.target.name==='debt_filter_mod'){state.debtFilterMod=event.target.value;render();}
 else if(event.target.name==='debt_sim_ack'){state.debtSimAck=event.target.checked;render();}
 else if(event.target.name==='fgts_ack'){state.fgtsAck=event.target.checked;render();}
 else if(event.target.name==='veic_ack'){state.veicAck=event.target.checked;render();}
});
document.addEventListener('submit',async event=>{const form=event.target;if(!form.dataset.form)return;event.preventDefault();if(state.busy)return;state.busy=true;renderBusy(true);localFlow('Enviar '+form.dataset.form);try{
 if(form.dataset.form==='lookup'){state.pixAmount=amount(form.elements.amount);state.pixKey=form.elements.key.value;state.pixPaymentMethod='SALDO_CONTA';const r=await api('api/v1/pix/consultas','POST',{chave_pix:state.pixKey});if(r.ok){state.query=r.data;go('recipient');}}
 else if(form.dataset.form==='fgts-sim'){
   const valor_solicitado=amount(form.elements.amount);
   const quantidade_parcelas=parseInt(form.elements.years.value,10);
   state.fgtsForm={valor_solicitado,quantidade_parcelas};
   const r=await api(`api/v1/clientes/${state.client}/saque-fgts/simular`,'POST',{valor_solicitado,quantidade_parcelas});
   if(r.ok){state.fgtsSim=r.data;state.fgtsAck=false;render();}
 }
 else if(form.dataset.form==='veic-sim'){
   const valor_bem=amount(form.elements.bem);
   const valor_entrada=amount(form.elements.entrada);
   const quantidade_parcelas=parseInt(form.elements.installments.value,10);
   state.veicForm={valor_bem,valor_entrada,quantidade_parcelas};
   const r=await api(`api/v1/clientes/${state.client}/financiamento-veiculos/simular`,'POST',{valor_bem,valor_entrada,quantidade_parcelas});
   if(r.ok){state.veicSim=r.data;state.veicAck=false;render();}
 }
 else if(form.dataset.form==='web-debt-sim'){
   const valor_solicitado=amount(form.elements.amount);
   const quantidade_parcelas=parseInt(form.elements.installments.value,10);
   const codigo_modalidade=form.elements.modality.value;
   state.debtSimForm={codigo_modalidade,valor_solicitado,quantidade_parcelas};
   const r=await api(`api/v1/capacidades/painel-dividas/${state.client}/simular`,'POST',{codigo_modalidade,valor_solicitado,quantidade_parcelas,consumidor:'REDE_AGENCIAS_WEB'});
   if(r.ok){state.web.simResult=r.data;renderWebPortal();}
 }
 else if(form.dataset.form==='debt-sim'){
   const valor_solicitado=amount(form.elements.amount);
   const quantidade_parcelas=parseInt(form.elements.installments.value,10);
   const codigo_modalidade=form.elements.modality.value;
   state.debtSimForm={codigo_modalidade,valor_solicitado,quantidade_parcelas};
   const r=await api(`api/v1/capacidades/painel-dividas/${state.client}/simular`,'POST',{codigo_modalidade,valor_solicitado,quantidade_parcelas,consumidor:'APP_PF_BANESTES'});
   if(r.ok){state.debtSimResult=r.data;state.debtSimAck=false;render();}
 }
 else if(form.dataset.form==='offer-consent-popup'||form.dataset.form==='save-preferences'){
   const selected=new Set([...form.querySelectorAll('input[name="offer"]:checked')].map(el=>el.value));
   const escolhas=offerCatalog.map(o=>({tipo_oferta:o.tipo_oferta,autorizada:selected.has(o.tipo_oferta)}));
   const r=await api(`api/v1/clientes/${state.client}/preferencias-ofertas`,'POST',{escolhas});
   if(r.ok){
     state.offerPrefs=r.data;
     if(form.dataset.form==='offer-consent-popup'){state.offerConsentModal=false;state.offerSavedNotice=true;render();}
     else{toast('Preferências atualizadas com registro auditável.',true);render();}
   }
 }
 }catch(error){console.error(error);toast(error.message,true);}finally{state.busy=false;renderBusy(false);}});
$('#android-back').onclick=()=>{if(!state.busy)back();};
$('#android-home').onclick=()=>{if(!state.busy){state.stack=[];go('desktop',false);}};
$('#android-multi').onclick=()=>{if(!state.busy)go(state.screen==='desktop'?state.lastBanestes:'desktop',false);};
$('#open-history').onclick=openHistory;$('#close-history').onclick=closeHistory;
$('#close-dialog').onclick=()=>$('#tool-dialog').close();$('#close-inspector').onclick=closeInspector;
$('#map-search').addEventListener('input',event=>{state.diagram.search=event.target.value;renderTopologyMap();});
$('#map-stage-wrap').addEventListener('scroll',queueMapEdges);
window.addEventListener('resize',queueMapEdges);
setInterval(()=>{$('#phone-time').textContent=new Date().toLocaleTimeString('pt-BR',{hour:'2-digit',minute:'2-digit'});},1000);
async function loadClients(){
 const [r,clk]=await Promise.all([api('api/v1/clientes','GET',null,null,true),api('api/v1/demo/relogio','GET',null,null,true),loadTopology()]);
 if(clk?.ok&&clk.data?.data_referencia)syncPhoneDate(clk.data.data_referencia);
 if(!r.ok||!r.data.itens.length)throw new Error('Reabra a página para carregar os perfis.');
 state.clients=r.data.itens;
 selectClient(state.clients[0]);
}
render();
loadClients().then(()=>localFlow('Abertura do app')).catch(error=>toast(error.message,true));
