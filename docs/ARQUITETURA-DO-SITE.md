# LOWCOST EUROPA — Arquitetura do site

Referência reconciliada com o código versionado em 01/12/2026.
Scope técnico aceite: concluído. Estado/autorizações: [PROJECT_STATE.md](../PROJECT_STATE.md).

## Aplicação e operação

Monólito Django 5.2 LTS / Python 3.12 com PostgreSQL e templates no servidor.
HTTPS → Nginx → Gunicorn → Django → PostgreSQL, em OVH, com systemd.
Administração através de workflows GitHub; não reinstalar Desktop Commander ou runners antigos por instruções de fases passadas. Não há rebuild autorizado.

## Catálogo

ProductFamily é permanente; Offer tem identidade global `(source, external_product_id)`.
OfferFamilyPlacement controla a apresentação pública sem duplicar produtos.
OfferObservation, CandidateDecision, CandidateFamilyMoveEvent e OfferClick mantêm factos/histórico.
As cinco famílias operacionais preservam nomes e ordem da base de dados; famílias retiradas ficam no histórico.

### Cinco montras manuais

Cavitação, Microdermoabrasão, Pressoterapia, HIFU / EMS e Diodo Laser usam
os URLs originais fornecidos pelo proprietário. `publish_owner_affiliate_link`
valida identidade, título e preço PT/EUR pela integração existente e guarda
o link literalmente na fonte `ALIEXPRESS_OWNER`, sem regeneração.
Essa fonte não afirma promoção verificada: conserva estado `UNKNOWN` e
timestamp de verificação promocional nulo. A publicação conta até 20
placements por categoria, incluindo ofertas ocultas ou inativas.

O painel destas categorias permite ocultar da montra, preservando oferta,
URL e histórico; recusa as operações legadas de rever, aprovar, rejeitar,
revalidar, mover ou publicar gerando links. Procedimento atual:
[publicação, higiene e indisponibilidade das montras manuais](operations/cavitation-manual-only-availability-20261109.md).

### Fluxo legado preservado

O fluxo seguinte permanece documentado para histórico e testes; não é usado
para publicar nas cinco montras manuais.
Discovery produz apenas candidatos PENDING / A REVER. Owner autenticado aprova/rejeita em `/painel/`.
Approval atesta o protocolo fixo Portugal + origem PL/CZ/FR/ES/DE; a primeira ligação afiliada é obtida apenas na publicação humana.
Uma Offer nova fica escondida até publicação humana. Approval não é feedback positivo de ranking.
Rejeições semânticas e movimentos de classificação ficam isolados por família.

## Montra e encaminhamento

Leituras públicas consultam PostgreSQL sem chamar AliExpress.
O gate central em public_eligibility.py exige Offer ativa, editorialmente visível,
link afiliado HTTPS e protocolo não nulo/não futuro. Admite `ALIEXPRESS_OWNER` pela proveniência
manual; para `ALIEXPRESS` exige promoção `ELIGIBLE` verificada. O painel manual
não é prova de ausência de placements legados: ofertas legadas elegíveis também
podem aparecer na consulta pública, devendo ser verificadas nos dados.
Não existe expiração automática de sete dias das ofertas manuais. Metadados
individuais de ship-from são opcionais, nunca inferidos. A capacidade do comando
manual é 20 placements por categoria, distinta da contagem de cartões visíveis.

Home CTA → `#familias`; compra → `/go/<offer_id>/`, que valida elegibilidade,
regista o clique mínimo e redireciona ao parceiro. Não existe checkout próprio.
WhatsApp → `/contactar/whatsapp/` → número aprovado 351965471236.
Cliques não provam compras ou comissões.

## AliExpress e tarefas

AliExpressClient centraliza signing, HTTP, normalização, lock/cadence, retries,
Retry-After, backoff/jitter e rate-limit breaker.
O único monitor automático de catálogo autorizado é `monitor_cavitation_availability`,
que abrange as cinco montras manuais. Os units versionados definem uma execução
a cada 10 minutos, com lote máximo de 10. O monitor verifica indisponibilidade,
sem alterar preços, títulos, imagens ou links; não publica nem reativa ofertas.
Erros transitórios não ocultam produtos. Os critérios de confirmação estão no
runbook das montras; units versionados não provam ativação na VPS.

Descoberta semanal e manutenção horária legadas devem permanecer desativadas.
As suas definições e testes são preservados para histórico/reprodução; não
constituem instruções para reativar descoberta, geração de links ou manutenção
automática nas cinco categorias.

Estado partilhado em `/run/lowcost-europa/`, provisionado por tmpfiles.
PrivateTmp permanece compatível com os locks partilhados.

## Evidência e limites

Estimativa de entrega/destino não prova origem, armazém ou ausência de alfândega.
Não fabricar país, seller, stock, reputação, avaliação ou conversão.
No fluxo legado, approval humano atesta a página real e a publicação obtém a
ligação afiliada pela API. A proveniência de um URL manual não certifica
comissão, stock, origem logística ou prazo de entrega.
Não publicar garantias sem evidência.

Indexação e ativação comercial/legal dependem das autorizações do Owner e da
configuração efetiva registadas no estado do projeto; não se deduzem desta
referência arquitetural. Conclusão técnica não substitui essas autorizações.
Scripts e testes de recuperação preservados não certificam timers ativos;
estado do VPS requer inspeção atual. Documentos de fases anteriores são históricos,
não planos para executar novamente. Consulte [índice](README.md).
