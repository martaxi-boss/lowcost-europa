# LOWCOST EUROPA — Constituição Operacional do Catálogo

Status: regra permanente do projeto.

## Âmbito atual — cinco montras manuais

Reconciliado em 01/12/2026 com o código e o [estado do projeto](../../PROJECT_STATE.md).
Cavitação, Microdermoabrasão, Pressoterapia, HIFU / EMS e Diodo Laser usam o
[procedimento das cinco montras manuais](../operations/cavitation-manual-only-availability-20261109.md).

- A publicação usa `publish_owner_affiliate_link`, com o URL original fornecido pelo proprietário, sem regeneração. O comando valida identidade, título e preço PT/EUR pela integração existente e cria a fonte `ALIEXPRESS_OWNER`.
- A proveniência manual não constitui uma alegação de promoção afiliada verificada: a oferta é criada com `affiliate_promotion_status=UNKNOWN` e `affiliate_promotion_verified_at=None`. Não preencher esses campos com verificações fictícias.
- O limite do comando é **20 placements por categoria**, incluindo ofertas ocultas ou inativas. Acrescentar não usa `--replace-family`; produtos anteriores e URLs originais devem ser preservados. A higiene limita-se aos vínculos residuais de ofertas já ocultas, identificados nos dados, preservando ofertas e histórico.
- Descoberta semanal e manutenção automática legadas devem permanecer desativadas. O único monitor automático do catálogo é `monitor_cavitation_availability`, para as cinco categorias, com lote máximo de 10 e timer versionado a cada 10 minutos. Não gera links nem reativa ofertas; a configuração carregada na VPS exige verificação própria.

As secções de discovery, Candidates, approval, revalidação e aprendizagem
abaixo descrevem o **fluxo legado**, que não é o caminho de publicação das
cinco montras manuais. Não autorizam reativar esse fluxo. Os princípios de
preservação de histórico, decisão do proprietário e informação factual mantêm-se.

## Hierarquia imutável

1. Shipping / protocolo.
2. Família / relevância.
3. Decisão humana.
4. Editorial / montra.
5. Lifecycle factual.
6. Aprendizagem.

Nenhum preço, comissão, vendas, rating, popularidade ou preferência comercial ultrapassa o protocolo.

## Shipping hard gate

Discovery pode criar Candidates PENDING com shipping desconhecido e a fila privada **A REVER** não tem cap20. A regra fixa de approval continua a exigir entrega em Portugal e ship-from dentro de **PL, CZ, FR, ES ou DE**. O ato humano de clicar **APROVAR** é a atestação do Owner de que abriu o anúncio real e confirmou integralmente esse protocolo fixo; não existe checkbox nem seleção configurável de país. UNKNOWN não é PASS para a decisão humana. É proibido inferir ship-from por título, moeda, seller, imagem, prazo, “EU warehouse”, “European warehouse”, “Spain warehouse” ou qualquer heurística.

## Decisão humana e editorial

APPROVE significa que o Owner abriu o anúncio e confirmou disponibilidade, equipamento, família, entrega em Portugal e origem dentro do conjunto permitido. O botão APROVAR é a própria atestação; não é necessário preencher país individual. Approval não é sinal positivo de aprendizagem da família; **APPROVE != PUBLISH**. Uma nova Offer aprovada nasce com `owner_hidden=True`. Approval nunca limpa `owner_hidden` de uma Offer existente. Campos históricos `ship_from_country` e `ship_from_verified_at` são preservados quando já existem, mas nunca são inventados.

No fluxo legado, só a ação editorial humana de publicar/voltar a publicar pode tornar `owner_hidden=False`. Essa publicação exige Offer ativa, família operacional, placement e affiliate URL válidos, atestação humana de protocolo válida, promoção afiliada verificada e vaga na montra. A primeira ligação afiliada é obtida na publicação humana, não na aprovação. O protocolo fixo desse fluxo atesta Portugal + origem dentro de PL/CZ/FR/ES/DE sem exigir persistência do país individual.

## Cap20

Nas cinco montras manuais, o comando de publicação conta **todos os placements da categoria**, até ao limite de 20, e não apenas os produtos visíveis. O histórico de Candidates ou approvals não determina essa capacidade. A campanha semanal legada conserva um guard independente de 20 Candidates PENDING por família, sem apagar Candidates existentes; essa lógica não autoriza reativar a campanha nas montras manuais.

## Public eligibility e /go/

O gate partilhado de storefront e `/go/` exige `is_active=True`, `owner_hidden=False`, affiliate URL HTTPS e `protocol_verified_at` não nulo/não futuro. A fonte `ALIEXPRESS_OWNER` é admitida pela proveniência manual do URL; a fonte legada `ALIEXPRESS` exige adicionalmente `affiliate_promotion_status=ELIGIBLE` e `affiliate_promotion_verified_at` não nulo. Isto não transforma um link manual numa confirmação de comissão.

Quando `PUBLIC_RECENT_PRICE_REQUIRED` está ativo, as ofertas `ALIEXPRESS` também exigem uma observação de preço EUR positivo das últimas 24 horas, sem usar evidência ES para a referência PT. A fonte manual conserva a exceção à antiguidade do preço.

Nas ofertas manuais, o passar do tempo não remove a oferta apenas por o preço observado envelhecer; o preço mantém a sua data factual. A verificação do protocolo no fluxo legado representa a atestação humana Portugal + origem dentro de PL/CZ/FR/ES/DE. `ship_from_country` e `ship_from_verified_at` permanecem como histórico opcional quando factual e conhecido, sem inferência a partir de título, imagem ou proveniência do URL. Oferta inelegível não redireciona nem cria click válido.

## Revalidação

REVALIDAR é novamente uma atestação humana de que o Owner abriu o anúncio e confirmou entrega em Portugal + origem dentro de PL/CZ/FR/ES/DE. Não há checkbox nem dropdown; a ação renova `protocol_verified_at` e não inventa país individual. Maintenance factual nunca renova o protocolo humano.

## Lifecycle factual

Indisponibilidade factual confirmada desativa `is_active`. Erros transitórios (429, 5xx, timeout, network/API transitória ou detalhe insuficiente) não desativam; registam UNKNOWN quando aplicável. Offers inativas não entram na manutenção normal e não são auto-reativadas. Automação nunca limpa `owner_hidden`.

## Rejeição contextual

A rejeição pode guardar sinais factuais/logísticos, um motivo semântico apropriado e uma observação livre em `CandidateDecision.note`. A nota é auditável, mas não vira automaticamente negativo semântico. Shipping failure, origem fora da whitelist e indisponibilidade factual não contaminam aprendizagem comercial; motivos semânticos explícitos como família errada, acessório/peça ou listagem inadequada podem alimentar learning da família.

## Aprendizagem isolada por família

Approval não produz feedback positivo de discovery ou ranking. A aprendizagem semântica usa as rejeições apropriadas e os movimentos de classificação isolados por família. Rejeições semânticas apropriadas podem ser sinais negativos; rejeições logísticas/factuais, Owner hide e seller unavailable não são negativos semânticos. O protocolo global (shipping, Portugal, whitelist, availability, dedupe, validade factual do protocolo, API safety e lifecycle) não é reaprendido por família.

## Mudar família

MOVE não é REJECT nem APPROVE. Deve preservar audit trail de origem, destino, título, actor e timestamp. Move-away é sinal de classificação incorreta para a família de origem; move-to é sinal de classificação plausível na família destino, mas não equivale a approval.

## História e autoridade

Candidates, Offers, Placements, Decisions, Observations, Clicks, Editorial Events e Family Move Events não são destruídos por mudanças de estado. Não existe auto-approval, auto-publication, auto-reactivation ou auto editorial rejection.

Estas invariantes não podem ser alteradas por discovery, refactor ou conveniência técnica. Qualquer mudança futura de shipping, approval, publicação, cap20, lifecycle, learning isolation ou history preservation exige **ORDEM EXPLÍCITA DO OWNER + AUDITORIA DO SUPERVISOR + TESTES DE REGRESSÃO**. Na ausência dessa autorização, FAIL CLOSED.

**Registo histórico do fluxo legado:** `PUBLIC LAUNCH: NO` era a condição desta política, sujeita a ordem explícita posterior do Owner. O estado e as autorizações atuais de publicação constam de [PROJECT_STATE.md](../../PROJECT_STATE.md); este registo não manda repor a política de lançamento de uma fase anterior.
