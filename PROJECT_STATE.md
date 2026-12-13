# Lowcost Europa — Project State

## Mercado ativo Portugal — decisão do proprietário de 13/12/2026

- Fase 1: investir SEO exclusivamente em Portugal. As seis rotas explícitas `/pt/` e `/pt/products/…` são o âmbito editorial; Search Console pesquisa Web, país Portugal (ISO alfa-3 `prt`), todos os dispositivos. A configuração externa do consumidor para o Core-sites é [seo-market-profile.json](docs/operations/seo-market-profile.json), compatível com Core-sites `e1a3d17e087bd173fd437aa62d9a1270fb3dcc87` ([PR #23](https://github.com/martaxi-boss/Core-sites/pull/23)). A CI valida o contrato e o filtro editorial com o Core fixado nesse commit, usando apenas dados sintéticos e sem dependência de runtime.
- Espanha permanece preparada e indexável, sem novos briefings/editoriais de crescimento nesta fase; restantes países europeus ficam para fases seguintes. Não iniciar uma nova fase automaticamente. A decisão de alargar depende de observações consistentes de ranking, impressões e cliques qualificados PT em janelas equivalentes de 7/28 dias e evidência comercial disponível (cliques de afiliado e vendas/comissões verificados separadamente).
- Preservar todas as 23 URLs, canonicals, hreflang pt-PT/es-ES/x-default, idiomas, montras manuais, links e condições comerciais verificadas. A auditoria técnica continua integral. O perfil é um filtro do planeamento do Core, não um filtro nos resultados do Google; não alterar IP/robots/noindex, sitemap, domínio, catálogo, preços, tracking, DNS ou runtime. Não reenviar URLs inalteradas.
- Usar a configuração na próxima execução do Core e exportações privadas do proprietário; sem Windsor.ai, novas APIs, serviços pagos, pixels ou OAuth. Não misturar impressões globais com métricas Portugal, não tratar ausência de dados como zero, não prometer ranking ou vendas. Próxima comparação após dados finalizados suficientes das melhorias de 13/12; rever ao fim de sete dias sem reescrever páginas por rotina.
- Referência: [orientação geográfica Google Search Central](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites). A versão pública pt-PT já está localizada; não desfazer a publicação comercial anterior por preferência de país.


## Evolução SEO semanal — 11/12/2026

- Manter o Core SEO existente e as cinco montras manuais, 23 URLs e ligações originais. Evolução proposta: contador privado por dia, motor, categoria e versão PT/ES; comparação entre duas janelas de sete dias apenas com histórico local suficiente, sem confundir pedidos com visitas, ranking ou vendas.
- Refinar descrições comerciais PT sem alterar características de produtos nem copy ES; auditar as seis páginas principais em Lighthouse móvel. Sem novas APIs, serviços pagos, pixels ou OAuth. Ver [plano e salvaguardas](docs/operations/seo-growth-weekly-20261211.md). Esta nota não certifica instalação.

## Robustez das fotografias — 11/12/2026

- A auditoria de todas as 90 imagens em 25 páginas identificou timeouts intermitentes no CDN `ae-pic-a1.aliexpress-media.com`, com resultados distintos por navegador; Firefox Windows carregou as 90. Não constitui prova de URL inválido nem autoriza substituir fotografias.
- A proposta ativa pedidos de imagens apenas junto ao viewport, com uma tentativa adicional limitada, placeholder explícito se o CDN continuar indisponível e recuperação de resposta tardia. Mantém URLs originais e não cria proxy, cópias de imagens ou pedidos afiliados.
- A validação exige CI, publicação controlada do ficheiro estático e nova auditoria estrita das 90 imagens. Um placeholder não é uma imagem carregada.

## Correção dos limites AliExpress — 11/12/2026

- A auditoria VPS #48678029291 confirmou alinhamento e uma falha real do monitor por `ApiCallLimit`, sem sinais de erro de autenticação, configuração ou base de dados na classificação do journal das últimas 48 horas.
- Correção proposta: um pedido de detalhe por lote de até dez produtos, no máximo uma consulta individual adicional quando faltar um ID, intervalo mínimo de dez segundos entre chamadas do monitor e timer de vinte minutos. Preservam-se os links originais, preços, regras de confirmação de indisponibilidade e o erro explícito se o limite persistir. Ausência de ID numa resposta de lote nunca é prova de remoção.
- A alteração requer CI, revisão/merge protegido, instalação do timer correspondente e nova evidência operacional. A existência desta nota não prova publicação nem resolução definitiva do limite externo.

## Higienização global e referência de alinhamento — 01/12/2026

Esta leitura consolida as cinco montras e prevalece sobre as contagens históricas abaixo. O [relatório de higienização](docs/operations/lowcost-hygiene-alignment-20261201.md) reúne a evidência e as condições do alinhamento final.

- **Catálogo confirmado na VPS:** 90 produtos públicos distintos e 90 placements — Cavitação 20, Microdermoabrasão 20, Pressoterapia 17, HIFU / EMS 17 e Diodo Laser 16. Zero placements de ofertas ocultas/inativas e zero IDs AliExpress duplicados na montra. As 253 ofertas, incluindo o histórico, foram preservadas; esta higiene não altera ofertas, links, preços ou placements.
- **Verificação pública:** [auditoria #46674795015](https://github.com/martaxi-boss/VPS/actions/runs/46674795015) confirmou as dez páginas PT/ES com os cartões e imagens esperados, e os 90 encaminhamentos HEAD com URL guardado exato e noindex. Homepages, robots e sitemaps responderam 200; isto não é uma nova prova de processamento ou indexação pelos motores.
- **Limpeza real:** [execução #46676556502](https://github.com/martaxi-boss/VPS/actions/runs/46676556502) removeu 102 ficheiros de bytecode obsoletos (624 438 bytes) e 13 diretórios vazios. Cinco pastas de rollback, com 20 ficheiros e 360 531 bytes, foram movidas intactas para `private/ops/deploy-backups-archived-20261201`, com os 20 SHA256 conferidos. A árvore Git ficou completamente limpa, incluindo ficheiros não versionados; hashes do catálogo, ambiente privado, PID da aplicação e fonte permaneceram iguais.
- **Serviços e recuperação:** aplicação, Nginx, PostgreSQL e SSH ativos; seis timers operacionais ativos e habilitados; descoberta semanal e manutenção legadas desativadas. A auditoria encontrou 16 dumps locais e validou checksum e leitura do arquivo mais recente, `lowcost-europa-20261201T144857Z.dump`. O marcador offsite registava sucesso às 03:45:35 UTC/Lisboa; não foi feito novo restauro remoto.
- **Correções versionadas:** índice, arquitetura e constituição do catálogo passam a refletir as cinco montras manuais. O serviço de relatórios recebe apenas uma descrição coerente com o comando AliExpress existente, sem alterar a execução. A rotina de branches passa a arquivar o SHA exato numa tag antes de retirar branches já integradas, preservando PRs abertas, branches protegidas e trabalho sem prova de integração.
- **Alinhamento:** a auditoria e a limpeza partiram de `458907a72ea528bfd3684cc76dcadd2854c419c8`, igual no GitHub e na VPS. O commit que contém esta atualização exige CI protegida e leitura posterior na VPS; o SHA final, a execução de alinhamento e os arquivos de branches são registados na PR desta intervenção. Não deduzir deployment apenas da existência deste texto.

## Diodo Laser / Remoção de tatuagens / Pigmentação — 16 produtos verificados em 01/12/2026

Esta atualização prevalece sobre as contagens históricas abaixo apenas para a categoria 5, `diodo-laser-remocao-tatuagens-pigmentacao`.

- **Montra atual:** os 12 links do proprietário identificaram 12 produtos novos, distintos pelos IDs AliExpress. Os quatro produtos públicos anteriores foram preservados e as ofertas 305–316 acrescentadas, totalizando **16 produtos públicos distintos** e quatro lugares livres até ao limite de 20 placements. Os 12 URLs foram guardados literalmente, sem regeneração ou substituição de links anteriores.
- **Higienização:** removido apenas o placement 185, associado à oferta 236 já oculta pelo proprietário. A oferta e o respetivo histórico permanecem guardados. Os quatro placements públicos anteriores, as cinco ofertas anteriores e os placements das restantes categorias ficaram inalterados; Cavitação e Microdermoabrasão conservam 20 placements cada; Pressoterapia e HIFU / EMS, 17 placements cada.
- **Tentativa revertida:** a [primeira publicação #46670533991](https://github.com/martaxi-boss/VPS/actions/runs/46670533991) falhou no quinto produto, 1005013045986830, com `CommandError` causado por `AliExpressAPIError`. O código específico do erro não foi registado. A transação inteira foi revertida; os quatro comandos anteriores não constituíram publicações persistidas. O [diagnóstico de leitura #46671056061](https://github.com/martaxi-boss/VPS/actions/runs/46671056061) confirmou os cinco placements originais, nenhuma das 12 ofertas novas persistida, a oferta oculta preservada e dados válidos do quinto produto.
- **Prova real:** a [nova publicação atómica VPS #46671680779](https://github.com/martaxi-boss/VPS/actions/runs/46671680779) passou às 14:50:59 UTC/Lisboa, com backup novo validado por checksum, 16 cartões nas páginas base/PT/ES, 12 imagens e preços reais PT/EUR no HTML, 16 encaminhamentos HEAD 302 com URL exato e noindex, a oferta oculta com 404 e zero aumento dos cliques dos novos produtos durante os testes.
- **Verificação visual:** os 16 cartões e as 16 fotografias carregadas foram confirmados em Chrome desktop, percorrendo a página para carregar as imagens diferidas. As dimensões das 12 novas, pela ordem das ofertas 305–316, foram 1254×1254, 2048×2048, 1254×1254, 2000×2000, 800×800, 2000×2000, 2000×2000, 2000×2000, 1000×1000, 2000×2000, 2000×2000 e 750×750. Não foram efetuados cliques afiliados nesta verificação.
- **Limites temporários da API:** na execução bem-sucedida ocorreram duas pausas por `ApiCallLimit`, nos produtos 1005013230986707 e 1005013035844517. A API indicou um segundo e a operação aguardou 10 segundos antes de uma única repetição de cada produto, respeitando os limites da configuração existente. Estes erros não foram tratados como indisponibilidade nem usados para atribuir uma causa específica à primeira tentativa.
- **Aplicação:** a operação usou o código `b787b52e13293b97d8775b25300798cda01f85fc`, igual no GitHub e na VPS no preflight. Fonte versionada limpa, ambiente privado e serviço preservados. Esta atualização do estado e do procedimento é apenas documental, sem alterações de código, dependências ou migrações; o alinhamento do commit final exige leitura própria na VPS.
- **Referência operacional atual:** [montras manuais, publicação, higiene e indisponibilidade](docs/operations/cavitation-manual-only-availability-20261109.md).

## HIFU / EMS — 17 produtos verificados em 01/12/2026

Esta atualização prevalece sobre as contagens históricas abaixo apenas para a categoria 4, `hifu`, apresentada como **HIFU / EMS**.

- **Montra atual:** sete links do proprietário identificaram sete produtos novos, distintos pelos IDs AliExpress. Os 10 produtos públicos anteriores foram preservados e as ofertas 294–300 acrescentadas, totalizando **17 produtos públicos distintos** e três lugares livres até ao limite de 20 placements. Os sete URLs foram guardados literalmente, sem regeneração ou substituição de links anteriores.
- **Higienização:** removido apenas o placement 215, associado à oferta 266 já oculta pelo proprietário. A oferta e o respetivo histórico permanecem guardados. Os 10 placements públicos anteriores, as 11 ofertas anteriores e os placements das restantes categorias ficaram inalterados; Cavitação e Microdermoabrasão conservam 20 produtos cada e Pressoterapia conserva 17.
- **Validação do fornecedor:** o [preflight #46664099367](https://github.com/martaxi-boss/VPS/actions/runs/46664099367) identificou sete IDs novos, sem ofertas existentes, mas a consulta de detalhe do segundo devolveu `ApiCallLimit`, com pausa indicada de um segundo. Uma [consulta isolada posterior #46664322039](https://github.com/martaxi-boss/VPS/actions/runs/46664322039) confirmou os seus dados antes de qualquer publicação. Esse limite temporário não foi tratado como indisponibilidade.
- **Prova real:** [publicação atómica VPS #46664605236](https://github.com/martaxi-boss/VPS/actions/runs/46664605236), concluída às 14:12 UTC/Lisboa. Passou na primeira execução, com backup novo validado por checksum, 17 cartões nas páginas base/PT/ES, sete imagens e preços reais PT/EUR no HTML, 17 encaminhamentos HEAD exatos, oferta oculta com 404 e zero aumento dos cliques dos novos produtos durante os testes.
- **Verificação visual:** as 17 fotografias carregaram no navegador. As dimensões das sete novas, pela ordem das ofertas 294–300, foram 800×800, 1080×1080, 2000×2000, 3024×3024, 863×863, 800×800 e 2127×2127. Títulos iguais de anúncios com IDs diferentes não foram usados como prova de duplicação.
- **Aplicação:** a operação usou o código `866ace67ceb93c3d606e5d91ad31d40dcd67f036`, igual no GitHub e na VPS no preflight. Esta atualização do estado e do procedimento é apenas documental, sem alterações de código, dependências ou migrações; o alinhamento do commit final exige leitura própria na VPS.
- **Referência operacional atual:** [montras manuais, publicação, higiene e indisponibilidade](docs/operations/cavitation-manual-only-availability-20261109.md).

## Pressoterapia — 17 produtos verificados em 01/12/2026

Esta atualização prevalece sobre as contagens históricas abaixo apenas para a categoria 3, `pressoterapia-vacuum-drenagem`, apresentada como **Pressoterapia / RF Tecar**.

- **Montra atual:** dos sete links recebidos, cinco identificam produtos novos e dois identificam produtos já públicos. Os 12 produtos anteriores foram preservados e as ofertas 289–293 acrescentadas, totalizando **17 produtos públicos distintos** e três lugares livres até ao limite de 20 placements. Os cinco novos URLs foram guardados literalmente.
- **Duplicados tratados:** o input `_c4qV98wZ` identifica o produto 1005013222978073, já publicado na oferta 225 com o URL manual `_c3mf6Dux`; o input `_c4qlYjez` identifica o produto 1005013065438120, já publicado na oferta 260 com `_c3H4YA7p`. Os URLs manuais existentes foram preservados, sem criar cartões duplicados nem substituir links. A oferta legada 154 também foi preservada, sem placement nesta categoria.
- **Higienização:** removidos apenas os seis vínculos de ofertas já ocultas pelo proprietário (placements 173, 176, 205, 211, 212 e 213). As ofertas 224, 227, 256, 262, 263 e 264 e o respetivo histórico permanecem guardados. Os 12 placements públicos anteriores e os placements das restantes quatro categorias ficaram inalterados; Cavitação e Microdermoabrasão conservam 20 produtos cada.
- **Prova real:** [publicação atómica VPS #46660295972](https://github.com/martaxi-boss/VPS/actions/runs/46660295972), concluída às 13:49 UTC/Lisboa. Passou na primeira execução, com backup novo validado por checksum, 17 cartões nas páginas base/PT/ES, cinco imagens e preços reais PT/EUR no HTML, 17 encaminhamentos HEAD exatos, seis ofertas ocultas com 404 e zero aumento dos cliques dos novos produtos durante os testes.
- **Verificação visual:** as 17 fotografias carregaram no navegador. As dimensões das cinco novas, pela ordem das ofertas 289–293, foram 1536×1536, 792×792, 800×800, 800×800 e 2017×2078. A deduplicação utiliza o identificador AliExpress; títulos iguais de anúncios com IDs diferentes não foram usados como prova de duplicação.
- **Aplicação:** a operação usou o código `ad1ec6c831101d099ce5885f4450755531dccee2`, igual no GitHub e na VPS no preflight. Esta atualização do estado e do procedimento é apenas documental, sem alterações de código, dependências ou migrações; o alinhamento do commit final exige leitura própria na VPS.
- **Referência operacional atual:** [montras manuais, publicação, higiene e indisponibilidade](docs/operations/cavitation-manual-only-availability-20261109.md).

## Microdermoabrasão — 20 produtos verificados em 01/12/2026

Esta atualização prevalece sobre as contagens históricas abaixo apenas para a categoria 2, `hydrodermoabrasao-aqua-facial-multifuncoes`.

- **Montra atual:** 19 produtos públicos anteriores preservados e o último link manual do proprietário acrescentado, totalizando **20 produtos públicos distintos**. Oferta nova 288, produto AliExpress 1005013500835267; URL original guardado literalmente. A categoria atingiu o limite de 20 placements.
- **Higienização:** o preflight final encontrou 19 placements públicos e nenhum vínculo residual; esta adição não removeu placements anteriores. A limpeza do primeiro lote tinha removido apenas os oito vínculos de ofertas já ocultas (164, 167, 168, 170, 192, 193, 194 e 197). As ofertas históricas 215, 218, 219, 221, 243, 244, 245 e 248 permanecem guardadas. As restantes quatro categorias mantiveram os seus vínculos; Cavitação conserva 20.
- **Prova real atual:** [publicação atómica final VPS #46656181487](https://github.com/martaxi-boss/VPS/actions/runs/46656181487), concluída às 13:26 UTC/Lisboa. Backup com checksum, 20 cartões nas páginas base/PT/ES, imagem e preço real PT/EUR do novo produto no HTML, 20 encaminhamentos HEAD exatos e zero aumento dos cliques da nova oferta durante os testes.
- **Verificação visual:** a nova fotografia carregou no navegador com dimensões 2000×2000. As 19 fotografias anteriores tinham sido verificadas nos dois lotes anteriores.
- **Histórico:** o [lote de oito #46652536120](https://github.com/martaxi-boss/VPS/actions/runs/46652536120) acrescentou as ofertas 277–284 e deixou 16 produtos; o [complemento de três #46654409614](https://github.com/martaxi-boss/VPS/actions/runs/46654409614) acrescentou as ofertas 285–287 e deixou 19. A primeira tentativa do lote de oito foi revertida integralmente e diagnosticada antes da repetição, como detalhado no procedimento. Os dois complementos posteriores passaram na primeira execução.
- **Aplicação:** a adição final usou o código `96be86707992d512b48bcaacca96dfb52d314a4e`, igual no GitHub e na VPS. Esta atualização do estado e do procedimento é apenas documental, sem alterações de código, dependências ou migrações.
- **Referência operacional atual:** [montras manuais, publicação, higiene e indisponibilidade](docs/operations/cavitation-manual-only-availability-20261109.md).

## Cavitação — quatro adições e higienização verificadas em 01/12/2026

Esta atualização prevalece sobre as contagens históricas abaixo apenas para a categoria 1, `cavitacao-rf-vacuum-corpo`.

- **Montra:** 16 produtos públicos anteriores preservados e quatro links manuais do proprietário acrescentados, totalizando **20 produtos públicos distintos**. Ofertas novas 270–273; URLs afiliados guardados literalmente, sem regeneração.
- **Higienização:** removidos apenas os quatro vínculos residuais de ofertas já ocultas pelo proprietário (placements 144, 145, 146 e 156). As ofertas 195, 196, 197 e 207, os seus URLs e o histórico permanecem guardados. As restantes quatro categorias mantiveram os seus vínculos e ofertas.
- **Prova real:** [publicação atómica e verificação VPS #46648869227](https://github.com/martaxi-boss/VPS/actions/runs/46648869227), concluída às 12:43 UTC/Lisboa. Backup com checksum, 20 cartões nas páginas base/PT/ES, quatro imagens e preços reais PT/EUR no HTML, 20 encaminhamentos HEAD exatos, quatro ofertas ocultas com 404 e zero aumento dos cliques dos novos produtos durante os testes.
- **Verificação visual:** as quatro fotografias carregaram no navegador, com dimensões naturais positivas. Não foi realizado novo ensaio em telemóvel físico nesta intervenção.
- **Aplicação:** a operação de dados usou o código `68bc3c4a2921a0db31d29fad6446234a733d1229`, já igual no GitHub e na VPS. Esta atualização do estado e do procedimento é apenas documental, sem alterações de código, dependências ou migrações.
- **Referência operacional atual:** [montras manuais, publicação, higiene e indisponibilidade](docs/operations/cavitation-manual-only-availability-20261109.md). As instruções antigas de lote 5 e timer de duas horas nesse documento foram substituídas pelo comportamento atual do código; a configuração carregada na VPS exige verificação própria.

## Estado operacional vigente — revisão de 18/11/2026

Esta secção prevalece sobre o histórico abaixo e aplica as instruções do proprietário de 12 e 16/11. A revisão inicial de sete dias foi **entregue em 16/11/2026** nesta conversa; não a repetir. Continuar a mesma tarefa de seis em seis horas, sem duplicados.

- **Medição:** Windsor.ai está proibido, tal como Ads, OAuth permanente, métricas pagas, pixels ou novos fornecedores. Referências Windsor abaixo são apenas evidência histórica. O contador Nginx mede pedidos identificados por origem, não visitantes únicos, cliques oficiais, impressões ou posições.
- **Google:** entrega TXT resolvida: Success/23 descobertas em 09/11. As seis inspeções PASS de 08/11 são históricas; não significam 23 páginas indexadas. Não reabrir a linha XML antiga como avaria enquanto o TXT funcional estiver confirmado.
- **Bing, leitura autenticada de 18/11 cerca das 00:34:** XML Success/23/0 erros/0 avisos; principal e cinco categorias originais continuam Discovered but not crawled. Desempenho 11–17/11: 0 cliques e impressões no relatório, sem páginas/consultas utilizáveis, sem detalhe Portugal e sem data efetiva de atualização. Não inferir zero tráfego total nem posição zero.
- **Restantes motores:** Yandex mantém Sitemap files read-only/Add disabled; XML ainda não submetido. Enviar uma vez apenas quando a própria interface permitir. Brave conserva seis resultados públicos históricos de 08/11; Seznam principal confirmada e categorias por confirmar. Yahoo/DuckDuckGo sem inclusão confirmada. Erro ou ausência numa consulta isolada não prova ausência total. Respeitar os bloqueios de acesso já comunicados; não repetir login/CAPTCHA, re-fetch ou reenvios inalterados.
- **Técnica:** nova leitura pública de 18/11 a partir das 04:37 confirmou as 23 URLs com HTTP 200, sem redirecionamento, canonical autorreferente e sem noindex detetado; XML/TXT coincidem em 23 URLs únicas e robots anuncia ambos. Isto não prova processamento/indexação pelos motores, igualdade GitHub/VPS, contagem atual da montra ou estado interno IndexNow. O workflow existente de 17/11 às 22:32 passou agregação privada e canário de nove rotas: [#44191044984](https://github.com/martaxi-boss/VPS/actions/runs/44191044984).
- **Conteúdo e operação:** Portugal prioritário, Espanha/hreflang preservados; cinco montras e 45 URLs manuais conforme autorização do proprietário. Não reativar descoberta, manutenção legada ou geração automática de links. Alterar apenas defeito reproduzido ou lacuna comprovada. Não reenviar URLs inalteradas.

Esta ronda corrige registos operacionais; não altera código público, runtime, DNS/email, catálogo ou autenticação. A verificação pública foi executada no ambiente de análise e a leitura interna usou GitHub; **não é um novo job ou certificação Ferrari na VPS**. Os sete motores continuam por concluir.


## First usable Google performance rows — 10 November 2026, 13:27 Lisbon

Windsor's connected Search Console account `sc-domain:lowcost-europa.eu`, queried for **2–10 November 2026**, returned two page/day rows fetched at **2026-11-10T13:27:51 UTC**. Both refer to **8 November**, before the PT/ES SEO publication on 9 November.

| Page | Data date | Impressions | Clicks | CTR | Average position |
| --- | --- | ---: | ---: | ---: | ---: |
| https://www.lowcost-europa.eu/products/hifu/ | 2026-11-08 | 1 | 0 | 0% | 11 |
| https://www.lowcost-europa.eu/products/hydrodermoabrasao-aqua-facial-multifuncoes/ | 2026-11-08 | 1 | 0 | 0% | 86 |

This is the first usable performance evidence in this monitoring task, superseding the earlier empty-result baseline only for these returned rows. It is **two observed impressions, no clicks in those rows**, not proof of complete site traffic, sustained ranking, a particular query position or improvement caused by the later SEO publication. No rows dated 9–10 November were returned in this query.

Follow-up reads adding country, and country plus query, both returned **zero rows** for the same period. PT/ES country attribution and search terms remain unavailable; the reason for the difference in granularity was not established. Do not turn the empty detailed responses into zero traffic or infer the countries/queries.

No new integration, forced paid refresh, submission, runtime change or Ferrari certification. Google TXT Success/23 remains the delivery baseline; discovered URLs are not an indexed-page total. Historical instruction superseded: the first seven-day review was delivered on 16 November; do not repeat it. The same monitoring task remains active for all seven engines.


## PT/ES SEO implementation published — 9 November 2026

**This implementation round is deployed and verified. Sitemap delivery is successful; full index inclusion and ranking gains remain external outcomes to measure.**

- [PR #248](https://github.com/martaxi-boss/lowcost-europa/pull/248), application `f8a2165604c1a8eee015f1d5ff7a4626ce431e74`, [protected VPS rollout #42638965557](https://github.com/martaxi-boss/VPS/actions/runs/42638965557) PASS.
- Five ES categories now have reviewed Spanish buyer guides and distinct titles/descriptions, matching the existing five PT guides. Shared guide labels/caveats are localized; the ES category links back to its own locale. No efficacy/stock/price/delivery/guarantee claims or new URLs were introduced.
- Public robots.txt now advertises **both** the original XML and the text sitemap processed by Google. Both still contain the same 23 URLs and their content hashes are unchanged. The Google text sitemap Success/23 baseline below remains valid; the old XML report error does not cancel that success.
- Validation: [CI #42638623744](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42638623744), **795 tests PASS**; [audit #42638619220](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42638619220) PASS; [source browser #42638620025](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42638620025), **18 checks PASS**, four widths with synthetic data.
- Real production readback: ten PT/ES guides, exact titles/descriptions, canonical/hreflang, locale navigation, public sitemap discovery, private routes, unchanged private environment, service and six timers PASS. Backup checksum and rollback preserved. Live browser inspection confirmed the Spanish HIFU guide and continued explicit labeling of PT reference prices.
- **Google URL Inspection:** `/es/products/hifu/` was still unknown/not indexed when inspected. After publication, a single request returned **Indexação solicitada** and the priority-crawl-queue message. This is request acceptance, not index inclusion. Other pages were not individually re-requested during this round; the successful sitemap covers all 23.
- Windsor Search Console query for 2–8 November with date/page/click/impression/CTR/position fields returned **zero rows**. There is no usable performance baseline from that query, not proof of zero traffic. Do not fabricate a zero snapshot, measured ranking uplift, or complete index inclusion.
- Scope preserved: no catalog/link/market-evidence mutation, new dependency, migration, paid service, DNS/TLS/Nginx edit or recurring task. Temporary rollout workflow removed and evidence retained. Work used GitHub/SSH and authenticated browser, not a new Ferrari engine-job certification.
- [Current PT/ES SEO operating reference](docs/operations/seo-pt-es-core-20261108.md) replaces its obsolete pre-deployment gates. Next work is driven by actual search/indexing/conversion observations, with PT/ES focus. This documentation-only closeout needs no restart.

## Google sitemap delivery resolved with text format — 9 November 2026

**Google has successfully read the alternative sitemap and discovered all 23 URLs.** This supersedes the earlier unresolved-delivery status below.

| Search Console field | Authenticated observed value |
| --- | --- |
| Property | `https://www.lowcost-europa.eu/` (URL-prefix) |
| Sitemap | `/sitemap.txt` |
| Type | Sitemap |
| Submitted / Last read | 09/11/2026 / 09/11/2026 |
| Status | **Sucesso** |
| Discovered pages / videos | **23 / 0** |

- **Implemented and deployed:** [PR #246](https://github.com/martaxi-boss/lowcost-europa/pull/246), application `0cd0267d7c7bdfd325f30cc530d8bf537804653f`, [protected VPS rollout #42637158569](https://github.com/martaxi-boss/VPS/actions/runs/42637158569) PASS. Text and XML use one shared source of public URLs. No manual duplicate list, dependencies, migrations or recurring tasks.
- **Production verification:** 23 matching unique URLs, 1374 UTF-8 bytes, text SHA-256 `5b8e1907b8f6fd188e59df0360ce7ae69c7e17a970b7a702964e818ef4a7c560`; GET/HEAD 200; old XML hash unchanged; PT/ES pages, private routes, unchanged private environment, app and six timers PASS. Backup validated before activation and rollback preserved.
- **Code validation:** [CI #42636910681](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42636910681) and [audit #42636910597](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42636910597) PASS. Regression tests cover XML/text parity, retired categories, GET/HEAD, rejected POST and host/indexing/locale privacy gates.
- **Authenticated acceptance:** text sitemap submitted once in the URL-prefix property. Google first acknowledged submission, then the actual table showed **Sucesso**, type Sitemap, last read 9 November and 23 discovered pages. This is processing confirmation, beyond the submission receipt. [Open the verified property report](https://search.google.com/search-console/sitemaps?resource_id=https%3A%2F%2Fwww.lowcost-europa.eu%2F).
- **Remaining distinction:** the old XML row still shows couldn't fetch / unknown / 0. The precise cause of that XML/address-specific failure is not proven; changing both format and address does not isolate it. The successful text sitemap supplies the same pages through an officially supported format, so XML report repair is no longer a blocker to sitemap delivery. **23 discovered pages does not mean 23 indexed pages or improved rankings.**
- **Hygiene and execution boundary:** temporary rollout workflow removed, logs preserved, no DNS/TLS/Nginx/robots edits. Work used GitHub Actions/SSH and authenticated Search Console; no new Ferrari engine-job certification. This final state update is documentation only and requires no restart.

## GitHub/VPS alignment audit — 9 November 2026, 14:34–14:35 Lisbon

**Audit completed; no functional source/configuration mismatch or HTTP blocker reproduced. Google sitemap processing remains unresolved.**

[Real VPS and independent GitHub-runner audit #42635910916](https://github.com/martaxi-boss/VPS/actions/runs/42635910916) completed successfully:
- VPS application SHA `0f47a0a6d22343979352adaecaae25228d0ce3e7`; compared against GitHub `02b5e9132c7d45ea63135aceab97e393bbf91dea`. Tracked working tree clean; only `PROJECT_STATE.md` differs. Executable trees `apps/config/deploy/requirements/manage.py` match. Documentation-only descendants do not require a restart.
- Actual application process is active and its working directory is `/srv/projects/lowcost-europa`. The Nginx enabled configuration resolves to the tracked `deploy/nginx/lowcost-europa.eu.conf`, byte-identical; Nginx configuration test passes. Expected three server declarations; no Google-specific match, GeoIP, proxy-protocol or limit_req directives found in the configuration snapshot.
- Two independent HTTP matrices, one from the VPS and one from the GitHub runner, each tested seven sitemap profiles (default, PT/ES/FR Accept-Language, gzip acceptance, claimed Googlebot and claimed Google-InspectionTool). Every profile returned HTTP 200, 23 unique URLs and the same XML SHA-256 `db918094c963189fba30c6908c897eccd197857441d5ae6f6c3c3d97649982a6`. User-agent profiles are compatibility tests, not proof of actual crawler visits.
- All 23 sitemap targets were tested independently from each location: HTTP 200 without redirect, matching canonical and no detected meta noindex. Both summaries: `distinct_xml_hashes=1, failures=[], tested_urls=23`.
- Previous transport/log audit [#42634428350](https://github.com/martaxi-boss/VPS/actions/runs/42634428350) validated TLS and public robots; no host-scoped sitemap/robots errors in the bounded log sample. Shared combined access logs lack Host and cannot independently attribute all candidate crawler requests to this vhost. Verified Google inspection traffic is not evidence that the ordinary sitemap crawler has processed the XML.
- **URL-prefix experiment completed after explicit owner approval:** property `https://www.lowcost-europa.eu/` was automatically verified using existing domain proof, without DNS edits. Domain property retained. The prefix report already displayed the same sitemap error before submission. One submission was accepted, but one subsequent reload still showed unknown type / couldn't fetch / zero discovered. This did not resolve the issue and does not prove a domain-property-specific fault.
- Google host crawl stats showed both apex/WWW without problems, 37 requests and 488 ms average, but last update 7 November; this is historical reporting, not current health proof. Manual actions: no problem detected.
- **Conclusion and limits:** tested source, active paths, vhost and public delivery are aligned. No demonstrated defect justifies a speculative site/DNS/TLS change. The cause of Google's separate processing failure is still undetermined; do not describe it as resolved, a confirmed Google bug, or a server failure. No further submission was made during this alignment audit.
- Operational audit used GitHub Actions and the existing SSH connection; no new Ferrari engine job, installation, runtime deployment, database write or restart. Temporary diagnostic workflow removed after completion; run evidence retained.

## Authenticated Google sitemap follow-up — 9 November 2026, 14:15–14:16 Lisbon

This supersedes the signed-out/CAPTCHA access limitation and the pending-only Google processing description below.

- **Authentication restored by the owner.** The domain property was opened successfully in Google Search Console; no credentials or security codes are retained in this repository.
- **Current Sitemaps report:** `https://www.lowcost-europa.eu/sitemap.xml` shows **Não foi possível obter**, unknown type, submission date 09/11/2026 and 0 discovered pages. Its detail says **Não foi possível ler o mapa do site**, displays last read 09/11/26 and offers no more specific cause. The submission date was already present on arrival; no new submission was performed in this check and its origin is not inferred.
- **Public XML:** opening the report's own “ABRIR MAPA DO SITE” action loaded the canonical HTTPS XML in the same browser. It displays the sitemap namespace and 23 URL entries, including the original pages and PT/ES variants. No XML parse-error screen or login requirement appeared.
- **Fresh Google Live URL test of that exact sitemap, 14:15:57:** “O URL está disponível para a Google”; smartphone inspection tool; crawl allowed **Sim**; page fetch **Com êxito**; indexing allowed **Sim**. This is Google's direct fetch test, not a user-agent simulation. Per [Google's sitemap troubleshooting guidance](https://support.google.com/webmasters/answer/7451001), a successful Live URL page fetch tests Googlebot availability. It does not certify the separate sitemap processor, 23 discovered pages, or index inclusion; an XML sitemap need not itself be a search result.
- **Conclusion:** access succeeded in this live test while the Sitemaps processing report still fails. The underlying cause of that discrepancy remains unconfirmed; do not label it resolved, attribute it to cache, or change XML/DNS/TLS/robots speculatively. No sitemap resubmission, request to index the XML, manual IndexNow send, deployment or service restart occurred.
- **Preservation:** the six historical indexed-page confirmations and Bing Success/23 baseline remain as recorded below. The SEO report's corrected count remains **1 service + 6 timers**. This follow-up used the authenticated browser and GitHub, not a new Ferrari engine job.

## SEO publication and sitemap report correction — 9 November 2026

- **Latest verified application deployment:** `0f47a0a6d22343979352adaecaae25228d0ce3e7`, [VPS run #42629757550](https://github.com/martaxi-boss/VPS/actions/runs/42629757550), completed successfully at 13:56 UTC/Lisbon. Actual log output confirms backup checksum, five PT guides over public HTTPS, ES language isolation, canonical/hreflang metadata, XML sitemap with 23 unique URLs, private routes, unchanged private environment and clean tracked source. These supersede the older application SHA below.
- **Timer count corrected:** that SEO rollout checked **7 systemd units: 1 application service and 6 timers**, specifically catalog-maintenance, indexnow, backup, offsite-backup, offsite-backup-health and affiliate-report. The historical output label `SEO_SITE_AND_SEVEN_TIMERS=PASS` miscounts timers; retain the original evidence and interpret it as six timers. This does not inventory all other host timers. [VPS PR #420](https://github.com/martaxi-boss/VPS/pull/420) was merged and its description corrected; the temporary workflow is removed.
- **Google sitemap remains unconfirmed, not absent:** Windsor's connected domain account is `sc-domain:lowcost-europa.eu`. The sitemap query returned one aggregate row with null path/submission/download dates and numeric zeros. That is **no usable sitemap record**, not evidence that the sitemap was never submitted, successfully processed or rejected. The last direct Google API record remains [8 November, 19:07](docs/operations/international-search-followup-20261108-1911.json): HTTP 200, `isPending=true`, no lastDownloaded/type/contents. No new Google processing result has been obtained.
- **Current Google browser access boundary:** on 9 November the signed-out account flow reached Google's “Confirm you're not a robot” challenge. No CAPTCHA was solved, no sitemap resubmitted and no index request sent. A fresh authenticated check is still required to resolve the Google processing state. No XML, DNS, TLS or robots change is justified by the connector's null aggregate row alone.
- **Google index baseline retained:** the same official API evidence confirms the homepage and all five original `/products/` category URLs as indexed on 8 November. It does not certify all 23 sitemap URLs or the later `/pt/` and `/es/` variants. The Windsor performance query for 12 October–8 November returned only one row dated 7 November with zero clicks/impressions; this limited result is not a complete index inventory and cannot measure the SEO update published on 9 November.
- **Bing sitemap:** the latest authenticated baseline below is Success / 23 URLs discovered on 9 November; older Error/0 entries are historical. Page inclusion remains distinct.
- **Execution boundary:** this correction and evidence review used ChatGPT Work, GitHub and Windsor; no new Ferrari engine job, installation, runtime change or new monitoring schedule was performed. Existing historical evidence is preserved. This documentation-only update requires no service restart.

## Search follow-up — 9 November 2026, 07:14–07:17 Lisbon

- **Bing sitemap resolved at the reporting level:** authenticated Sitemaps now shows Success, 23 URLs discovered, zero errors/warnings; displayed last submit/crawl 9 November. No submission made in this run. This supersedes the older Error/0 entry below.
- **Bing page inclusion remains pending:** homepage and all five original categories separately reinspected: Discovered but not crawled, discovery 8 November. Sitemap processing is not page indexing.
- **Google fresh check blocked by signed-out session:** APIs Explorer with only webmasters.readonly reached a signed-out account chooser; no new authenticated report. Retain prior six-page index confirmations and unresolved pending sitemap baseline. No login/CAPTCHA retries, token export or expanded scope.
- **Other engines:** Yandex sitemap still read-only/Add disabled; Seznam categories unconfirmed; Yahoo query inconclusive; DuckDuckGo error 5401. Brave six-page baseline retained; no new confirmation claimed.
- **Preservation:** no runtime/site/DNS/mail/HTTPS/catalogue/panel change, duplicate submission or manual IndexNow send. Same monitoring task remains active; completion conditions unmet. [Detailed observations](docs/operations/international-search-20261108.md).


## Missão final PT/ES — correções implantadas e dependências externas identificadas

Este é o estado mais recente; as secções seguintes são fotografias históricas e não podem repor bloqueios já resolvidos.

- **Produção:** código `8d1752c0f3dee38fc3dc3c8f0bd1c067d5f2f858`, [deploy protegido #42539922392](https://github.com/martaxi-boss/VPS/actions/runs/42539922392) e [postflight independente #42540028628](https://github.com/martaxi-boss/VPS/actions/runs/42540028628) PASS. Backup PostgreSQL novo validado por checksum, checkpoints privados e rollback preservados. A primeira tentativa da missão provou rollback automático; a implantação final usou reload gracioso. Sem migrações/dependências novas, DNS, certificados, email ou alterações a outros projetos.
- **Governação encerrada:** ruleset ativo [26818755](https://github.com/martaxi-boss/lowcost-europa/rules/26818755), aplicado à main: bloquear eliminação/force-push, exigir PR e o check real `test` de GitHub Actions (integration 15368), zero revisores obrigatórios. Sem bypass automático. PRs #232, #233 e #234 passaram pelos checks e foram integradas. `audit` e `source-browser` são checks existentes com triggers por caminhos; exigir estes nomes globalmente sem alterar os triggers bloquearia PRs documentais.
- **Google/Windsor:** OAuth concluído pelo titular para `sc-domain:lowcost-europa.eu`, confirmado pelo conector. Definição não secreta da propriedade ativada na ENV existente; chave privada Windsor preservada. A API do próprio servidor devolve resumo vazio, e o painel Google também informa dados em processamento. O sync emite `GOOGLE_SEARCH_REPORT=AWAITING_DATA`, preserva o último relatório e não grava zeros fictícios. Painel privado distingue configuração de dados disponíveis; GET sem chamadas externas. A conta Windsor está em trial até 19/11/2026; não foi subscrito um plano pago.
- **Prova comercial:** 77 ofertas na tabela privada; 52 elegíveis tecnicamente antes do filtro de preço, das quais 45 cumprem o preço recente e podem aparecer na montra. Dessas 45, quatro têm origem individual registada editorialmente e 41 não têm essa prova. Revisão editorial não certifica armazém atual. Cinco ofertas já têm preço EUR ES no painel; o lote final de cinco consultas guardou quatro preços e um controlo UNKNOWN, além de observação válida anterior. Zero sinais de stock e zero prazos numéricos ES no lote. Não apresentar preços PT como preços ES: dados de referência PT identificados na homepage e nos cartões, ES separado na área privada. A recolha não alterou nenhum campo Offer, link, aprovação ou publicação (digest antes/depois PASS).
- **Limites do fornecedor:** detalhe sem identificador utilizável fica UNKNOWN, sem preço/prazo inventados. Recolha explícita limitada a cinco ofertas existentes, com cliente/cadência/lock/backoff atuais. Falhas de autenticação, API, rate-limit, runtime ou identidade divergente continuam a interromper. Observações ES não substituem preços PT, não reativam ofertas retidas por preço antigo e não adiam a manutenção PT. Sem tarefa recorrente nova, novos produtos ou links afiliados.
- **Testes:** [CI #42539750102](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42539750102), 797 testes PASS; [segurança #42539750116](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42539750116) PASS; [browser #42539750108](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42539750108), 18 verificações PASS em dados sintéticos. Produção HTTPS: 23 URLs, canonicals e 18 páginas de conteúdo com hreflang PT/ES/x-default PASS, rotas privadas 302/noindex/private. Painel staff renderizado com os dados reais em processo na VPS; não é aprovação humana por login no navegador. Avisos HSTS de subdomínios/preload preexistentes não foram alterados nesta missão.
- **Operação:** aplicação, manutenção, relatórios, IndexNow, backup local, backup externo e health externo com timers ativos. Serviços de relatório, IndexNow e backup externo/health com Result=success/ExecMainStatus=0. Checksum de backup validado; nenhum novo ensaio de restauro foi realizado nesta missão.
- **IndexNow:** 23 URLs aceites preservadas; postflight dry-run `public=23 changed=13 removed=0`, sem envio manual. Diferenças posteriores de conteúdo são tratadas pelo timer existente. Recibo não significa indexação.

### Indexação observada nos painéis e resultados públicos

| Motor/serviço | Prova efetiva e limite |
|---|---|
| Google | Homepage reconfirmada indexada. /pt/ e /es/ ainda desconhecidas no índice; /es/ Live disponível/indexável. As cinco categorias antigas tinham confirmação anterior, não foram todas reinspecionadas nesta ronda. Sitemap ainda não foi possível obter/0; relatórios de desempenho e páginas em processamento. As restantes URLs novas não têm inclusão confirmada. |
| Bing | Homepage descoberta, não rastreada; sitemap Error/0, Bingbot unable to access. Teste Live terminou com erro do próprio inspetor, sem nova prova de falha HTTP do site. |
| Yahoo | Sem resultado do domínio na consulta pública desta ronda; inclusão não confirmada. |
| DuckDuckGo | Erro público 5401; inclusão desconhecida. |
| Brave | Homepage e cinco categorias visíveis, incluindo sitelinks; não é relatório autenticado de todas as URLs PT/ES. |
| Seznam | Homepage visível; categorias e páginas PT/ES sem inclusão confirmada. |
| Yandex | Ferramenta de sitemap em modo só leitura, Add desativado, relatórios atrasados; inclusão não confirmada. |

URL publicada, submetida, descoberta, rastreada e indexada são estados diferentes. Não houve nova submissão de sitemap/URL ou reenvio manual de IndexNow nesta missão. Nenhuma falha atual de XML/robots/canonical/HTTPS foi reproduzida que justifique alterar DNS ou transportes. Processamento dos motores, primeiras métricas e prova logística por SKU permanecem dependências externas, não sucesso fabricado.

[Registo operacional e provas adicionais: issue #206](https://github.com/martaxi-boss/lowcost-europa/issues/206). Esta atualização é documental; a sincronização final de HEAD e a remoção dos três workflows temporários são registadas nessa issue. O código/produção foi operado por Work/GitHub Actions e SSH existente, não como nova certificação de job Ferrari. BOOTSTRAP Ferrari consultado; arquitetura preservada. Expansão além de Portugal/Espanha e implementação do Core de Ranking SEO não foram iniciadas.


## Brave six-page public presence and Seznam homepage confirmed — 8 November 2026, 19:11 Lisbon

- **New public engine evidence:** Brave now displays the homepage and all five categories as separate search results. The category check used the focused products-path query; all five canonical URLs appeared as results in their own right, beyond the homepage sitelinks initially observed. Seznam now displays the canonical homepage as a search result; its five categories remain unconfirmed. These are direct observations of each engine's public results, not authenticated index reports or guarantees of permanent inclusion.
- **Authenticated rechecks:** Google sitemap at 19:07 remains pending, zero errors/warnings, without successful-processing confirmation. Bing at 19:06–19:09 still reports sitemap Error/0 and all six pages Discovered but not crawled. Yandex still disables sitemap additions; its Searchable pages tool also warns that reports/data may be unavailable or delayed. No index inclusion is inferred there.
- **Remaining:** Google/Bing sitemap processing, Bing six-page inclusion, Yandex inclusion, Seznam category inclusion and Yahoo/DuckDuckGo confirmation. Yahoo displayed no matching domain result in one public query; DuckDuckGo returned an unexpected-error page, leaving its state unknown.
- **Evidence and preservation:** [sanitized observations](docs/operations/international-search-followup-20261108-1911.json). No new submissions, speculative changes or reproducible site fault; no new proof of IndexNow regression. Existing monitoring remains enabled. This is documentation only.


## Authenticated Google API: six pages reconfirmed; sitemap pending — 8 November 2026, 18:56 Lisbon

- **Google confirmed all six again:** the official URL Inspection API returned HTTP 200, PASS and **Enviada e indexada** for the homepage and all five categories. Every result reports successful fetching, allowed crawling/indexing, mobile crawler and matching Google/user WWW canonical. This reconfirms the earlier six-page baseline; it does not represent six newly indexed pages.
- **New sitemap evidence:** the authenticated Sitemaps:list API returned HTTP 200 at 18:43 UTC, with **isPending=true**, warnings=0 and errors=0; lastSubmitted remains 00:35:17.963 UTC. No lastDownloaded, type or contents is returned. Google has not yet confirmed successful processing; the earlier fetch error is **not confirmed resolved**.
- **Evidence:** [sanitized API observations](docs/operations/google-search-console-20261108-1856.json) and [interpretation/remaining work](docs/operations/international-search-20261108.md). Only read-only calls were made; no sitemap or URL was re-submitted. Tokens, account identifiers, opaque inspection links and private logs are excluded.
- **Other engines still pending:** latest authenticated Bing baseline remains six pages Discovered but not crawled, sitemap Error/0; its later XML Live diagnostic and IndexNow dashboard displayed service errors, which do not establish site-fetch failure or a receipt regression. Yandex's read-only sitemap restriction, Brave category inclusion, Seznam inclusion and Yahoo/DuckDuckGo inclusion remain unconfirmed.
- **Continuation:** the owner's latest instruction retains the same monitoring task for all agreed engines (Google, Bing, Yandex, Brave, Seznam, Yahoo, DuckDuckGo). Do not close it solely on Google/Bing while that expanded scope remains unconfirmed. No new objective application fault was identified. This change records evidence only and requires no application restart.


## Five Brave category receipts; IndexNow stable — 8 November 2026, 17:00 Lisbon

- **New work completed:** each of the five existing category URLs was submitted once through Brave's official re-fetch form. Every submission displayed **Success / Thank you for your submission**. The homepage was not re-submitted. These are receipt confirmations, not category index-inclusion confirmations. Do not repeat them without a new technical reason.
- **IndexNow independently verified:** [read-only VPS check #42502446710](https://github.com/martaxi-boss/VPS/actions/runs/42502446710) compared two full snapshots against accepted state: 11 public / 11 accepted; both snapshots stable; accepted state unchanged by the check; three current differences (homepage, Cavitação and HIFU), zero removed. Accepted-state timestamp was 16:09:30 UTC. Sanitized existing timer events since 13:00 show HTTP 200 receipts for batches of 5, 4, 5 and 6 URLs. No manual endpoint request was sent. The earlier changed=4 is not a demonstrated instability or notification regression. Public observation timestamps/order can change with catalogue maintenance; exact historical content differences cannot be reconstructed from hashes alone.
- **Authenticated Bing recheck:** the homepage and all five categories remain **Discovered but not crawled**; sitemap remains **Error / 0 discovered**. Homepage Live URL at 16:56 again confirms **URL can be indexed by Bing / No SEO/GEO issues found**. No Bing resubmission or request-indexing action.
- **Authenticated Yandex recheck:** Sitemap files still explicitly states read-only mode; Add remains disabled. No submission or workaround.
- **Google evidence boundary:** after the owner restored authentication earlier today, a fresh homepage inspection confirmed **O URL está no Google / A página está indexada**, with successful smartphone Googlebot crawl dated 07/11/2026 22:53:01, indexing/crawl allowed and canonical WWW selected. The authenticated sitemap still could not be read, zero discovered. In this later session Google is signed out again and presents a CAPTCHA; no fresh sitemap result is inferred from that blocker.
- **No speculative site correction:** independent review and 22 anonymous public-page fetches found stable eligible content and valid sitemap transport. No new reproducible sitemap fault was identified. The site code, catalogue, DNS/mail, HTTPS and private panel were not changed. Initial diagnostic attempts failed on task-script access/journal permissions; the successful check preserved the existing private permissions. Temporary diagnostic script/workflow are removed; required state and rollback checkpoints are retained. Existing monitoring stays enabled because sitemap processing and Bing six-page inclusion are unresolved.


## Graceful reload deployed; Bing Live recovered — 8 November 2026, 13:42 UTC

Seven upstream connection refusals were correlated by second with controlled application stop/start events. [PR #225](https://github.com/martaxi-boss/lowcost-europa/pull/225) adds the missing Gunicorn HUP reload handler. Its test and audit checks passed. [Guarded production rollout #42486100692](https://github.com/martaxi-boss/VPS/actions/runs/42486100692) deployed `4f59453306aeebbc37849f9face098f8a2133c50`: **75/75 HTTPS requests returned 200** across homepage, robots and sitemap during an actual reload; the listening master stayed unchanged and old workers were replaced. Private panel/admin routes retained login redirects and noindex/private headers; private environment, operator data and Nginx checksums stayed unchanged. The app and IndexNow timer remained active. This removes a demonstrated update interruption mechanism; it does not establish the cause of the engines' sitemap errors.

**Authenticated Bing follow-up:** homepage Live URL at 13:42 again reports **URL can be indexed by Bing** and **No SEO/GEO issues found**, recovering from the 11:33 fetch failure. No causal claim is made from this timing. The homepage and all five category index inspections still report **Discovered but not crawled**; sitemap still **Error / 0 discovered**. No index request or sitemap resubmission was sent. Google currently redirects to its signed-out account chooser, so no fresh Google sitemap/index result is asserted; its earlier six confirmations remain historical evidence. Yandex's previously observed service-side read-only restriction is not reinterpreted as resolved.

Production checks are GitHub Actions→SSH evidence, not a new Ferrari engine-job certification. The existing monitoring task must remain active; the completion conditions are unmet. Required rollback checkpoints and IndexNow state are retained; only temporary task workflows are removed.


## Sitemap diagnosis and Bing Live regression — 08/11/2026, 11:34 Lisbon (latest)

- **Bing Live regression:** authenticated tests of sitemap at 11:31 and homepage at 11:33 now report unable to fetch / cannot be indexed. This supersedes the earlier successful homepage Live test; it is not confirmation that an indexed page was removed. The homepage index report remains Discovered but not crawled.
- **Independent transport passes:** [public probe #42476080980](https://github.com/martaxi-boss/VPS/actions/runs/42476080980) received HTTP 200, valid TLS and the same valid 922-byte/11-URL XML in all twelve request variants. No production change or resubmission.
- **Fresh correlation:** [server audit #42476188412](https://github.com/martaxi-boss/VPS/actions/runs/42476188412) found a DNS-forward/reverse verified Bing source receiving /sitemap.xml HTTP 200, 922 bytes, at 11:31:27. Logs are shared and lack the requested host, so this is time/path/size correlation, not definitive per-vhost attribution. No verified Google fetch is established by these samples.
- **Unresolved:** the engine-reported fetch failure has no reproduced site-side cause yet. Google/Bing sitemap acceptance, Bing six-page index inclusion and Yandex's read-only sitemap service remain pending. Do not make speculative runtime changes. [Detailed limitations and evidence](docs/operations/international-search-20261108.md).


## Yandex ownership confirmed — 08/11/2026 (latest)

- **Ownership confirmed by authenticated Yandex Webmaster:** Manage access shows the Owner role, verification by root HTML file and verification date 08/11/2026. The prior owner-action gate below is resolved. No verification value or account identifier is published here.
- **New external blocker:** Yandex Sitemap files explicitly reports read-only mode while its engineers restore service; Add is disabled. No sitemap was submitted and no workaround or duplicate IndexNow request was attempted.
- **Index inclusion remains unconfirmed in Yandex.** Ownership verification does not establish crawling or index inclusion. [Current authenticated observations](docs/operations/international-search-20261108.md).
- This update is documentation only; the previously deployed proof and configuration remain in place. Google/Bing sitemap errors and the Bing six-page index confirmations remain pending.


## Search follow-up — 08/11/2026, 10:21 Lisbon

- **New confirmed public result:** Brave displays the homepage; categories remain unconfirmed there. Seznam accepted the direct homepage submission; this is not index inclusion.
- **Yandex:** owner authentication/account creation completed, canonical property added, proof deployed privately via [PR #221](https://github.com/martaxi-boss/lowcost-europa/pull/221) and [VPS #42471054301](https://github.com/martaxi-boss/VPS/actions/runs/42471054301). **Owner must press Verify and accept the Webmaster agreement** before ownership, sitemap processing or indexing can be confirmed.
- **Current checks:** Google session restored; authenticated Google sitemap remains “Não foi possível obter” / zero. Bing sitemap remains Error / zero; homepage plus five categories show Discovered but not crawled. No duplicate requests.
- **IndexNow:** live dry run `public=11 changed=0 removed=0`, accepted state unchanged, no submission. 778 tests PASS; public routes, HTTPS and private-panel controls PASS.
- **Deployed application/config revision:** `ffbacda4c5c166e204a0bf2b8d621099480c8f7e`; later documentation-only alignment does not change runtime behavior. DNS/email preserved. [Full current evidence](docs/operations/international-search-20261108.md).


## Estado canónico e higienização — 08/11/2026 (atual)

- **Domínio único de produção:** `https://www.lowcost-europa.eu`; raiz → WWW por HTTPS 301. DNS de Dynadot, correio e certificados oficiais permanecem ativos. O domínio de teste DuckDNS e os subdomínios `sslip.io` deixaram de fazer parte do Nginx, dos hosts Django e da renovação de certificados da Low Cost Europa.
- **Código operacional:** branch GitHub `main` única, sem PR abertas. As 14 branches antigas foram eliminadas com proteção de SHA; as oito com trabalho próprio mantêm tags de arquivo `archive/lowcost-20261108/*`. Não reintroduzir branches de teste.
- **QA:** [PR #220](https://github.com/martaxi-boss/lowcost-europa/pull/220) integrada, 778 testes PASS, 15 checks de browser WWW PASS, segurança PASS; capturas de provas antigas retiradas da árvore, sem eliminar testes atuais.
- **VPS:** [higiene #42439717221](https://github.com/martaxi-boss/VPS/actions/runs/42439717221) PASS; 15 caches removidas e redução medida de 4352 KiB. Cinco categorias, sitemap, painel privado, indexação, Nginx e timers PASS. [Certificados antigos #42439829660](https://github.com/martaxi-boss/VPS/actions/runs/42439829660) removidos com prova de zero consumidores, certificado WWW e demais projetos preservados.
- **Fonte de procedimentos:** [relatório final e manutenção segura](docs/ops/LOWCOST-HYGIENE-20261108.md). As secções antigas de migração DNS, staging e `noindex` deste ficheiro **são históricas e não autorizam restaurar configurações ultrapassadas**.
- **Limite comercial:** a AliExpress ainda não certifica todos os SKUs, armazéns e prazos. Não inventar stock/disponibilidade nem garantias de entrega. O site público funciona tecnicamente, não há validação comercial integral.

## Bing homepage quality and IndexNow acceptance — 2026-11-08 00:46 Lisbon

- **Deployed PR #212:** `f1c1a3a8d3e6336721a201301cd43a7a8ac50cd1`. Homepage title is descriptive in all five existing languages; category image alternatives are meaningful/localized. [Rollout #42431236626](https://github.com/martaxi-boss/VPS/actions/runs/42431236626) PASS: 9/9 homepage images have alt text, canonical/index-follow/HTTPS and private login routes preserved; no configuration changes.
- **Bing live confirmation at 00:46:** URL can be indexed by Bing; **No SEO/GEO issues found**, replacing the previous two notices. This is live eligibility, not Bing index inclusion; the homepage remains Discovered but not crawled in the index report.
- **IndexNow resolved:** live submission returned **HTTP 200**, all eleven URLs received and key accepted. This supersedes the earlier HTTP 202/key-pending state. Index inclusion by individual participants is still unconfirmed.
- **Validation:** CI #42431063213, security #42431063206 and four-viewport source browser QA #42431063222 PASS; nine focused presentation tests passed locally. The broader local language tests lacked PostgreSQL; CI provided the database-backed full validation.
- **Remaining:** Google confirms the six inspected URLs indexed (details below); sitemap reports still show fetch errors despite real successful access. No repeat sitemap or individual indexing requests in this follow-up. [Current evidence](docs/operations/international-search-20261108.md).

## Search recheck — six Google pages confirmed indexed, 2026-11-08 00:35–00:37 Lisbon

- **Google confirmed individually:** homepage and all five categories show “O URL está no Google” / “A página está indexada”, HTTPS confirmed. This supersedes the earlier pending state for those six pages only. Institutional pages and other engines remain unconfirmed.
- **Bing:** homepage now Discovered but not crawled; Live URL says URL can be indexed by Bing; robots.txt Tester says sitemap Allowed. Sitemap report still Error / zero discovered. Verified Bing crawler access to the actual sitemap returned HTTP 200 (reverse DNS + forward match).
- **IndexNow:** live recheck again HTTP 202 for eleven public URLs; key validation still pending. Timer and proof file healthy. No duplicate individual indexing requests.
- **Google sitemap:** report still Couldn't fetch / zero discovered, re-submission accepted successfully. Per-page indexing confirmation remains valid independently of this report.
- **Evidence/preservation:** [recheck #42430294495](https://github.com/martaxi-boss/VPS/actions/runs/42430294495) PASS; DNS/email, HTTPS, app, timer and private operator permissions preserved. No runtime code/configuration change in recheck. [Detailed current report](docs/operations/international-search-20261108.md).


## International search discovery — 2026-11-08

- **Deployed:** PR #209, application revision `93c5dedcf0877eeff583b2863fe246d132c7225c`; 754 tests and security analysis PASS. Independent VPS checks #42428884310 and #42429109681 PASS. IndexNow timer active/enabled, private key proof HTTP 200, 11 public URLs received with HTTP 202 (key verification pending). Notifications are hourly and preserve pending state until HTTP 200; no index inclusion implied.
- **Bing:** property imported from Google after owner-approved read-only access; six direct URL submissions confirmed (homepage + five categories). Sitemap initially failed with The page is not accessible despite independent HTTP 200/TLS checks; re-submitted once, latest observed Processing / zero discovered. No confirmed successful sitemap processing or indexed page.
- **Other engines:** Brave homepage re-fetch submission accepted; DuckDuckGo and Seznam site queries showed no results, Yahoo no matching domain result. Yandex search and Brave status query required human verification. IndexNow shared receipt covers participants including Bing/Yandex/Seznam, without individual crawl/index confirmation.
- **Preservation:** external audit passes 11 public pages, three private endpoints, three canonical redirects and five synthetic bot agents. Panel/admin still require login and noindex/private. DNS/email records, HTTPS, Nginx, catalog and database schema preserved.
- **Evidence and limitations:** [international search report](docs/operations/international-search-20261108.md), [external HTTP evidence](docs/operations/international-public-audit-20261108.json). Pending engine processing is explicitly unresolved; do not declare indexing complete.

## Public technical launch and Google requests — 2026-11-07

- **Application deployed:** `51bee8009492c3cd5855f4aae71de3597fd1965b` from PR #207. [Guarded VPS launch #42422451050](https://github.com/martaxi-boss/VPS/actions/runs/42422451050) PASS: PUBLIC_INDEXING_ENABLED=true, legal identity privately provisioned, Django/Nginx healthy, no migrations. Main CI #42422298302 passed 744 tests; Chromium #42422298343 and source audit #42422298429 passed.
- **Public SEO:** external verification passed 11/11 sitemap pages with HTTP 200, index/follow, exact WWW canonical and no noindex header; 52/52 affiliate routes HTTPS with sponsored/nofollow. Panel/admin still require authentication and remain noindex/private, as do operational endpoints, search and noncanonical hosts. HTTPS and redirects remain valid; mail DNS unchanged.
- **Google confirmed:** domain ownership verified by additive Dynadot TXT; six individual indexing requests (home + all five categories) each accepted into the priority crawl queue. This is **not** confirmation of index inclusion.
- **Sitemap:** submission accepted, but the sitemap report initially still showed Couldn't fetch / zero discovered URLs. The live Google smartphone test at 22:59:54 successfully fetched the XML, with crawling and indexing permitted. Sitemap processing and actual indexing remain external pending states; do not declare them complete.
- **Legal data:** supplied by the owner, stored only in private VPS configuration, rendered on contact/terms/privacy. No real identity fields in source/tests/logs. Temporary encryption key and launch workflows removed, rollback preserved.
- **Closeout:** [full report](docs/operations/indexing-closeout-20261107.md) and [postlaunch public evidence](docs/operations/indexing-public-after-20261107.json). Final documentation alignment checks that only documentation differs from the deployed application revision and confirms clean Git/VPS state.


## Indexing preparation and verified domain — 2026-11-07

- **Current production evidence:** [VPS audit #42421004057](https://github.com/martaxi-boss/VPS/actions/runs/42421004057) confirms main and VPS at `bb3921b646102cba0af0f397bddfde8b2f37d39a`, clean tracked files, active Django, valid Nginx, HTTPS SAN apex+WWW and renewal timer. The earlier "DNS/cutover pending" section below is historical and superseded by this readback.
- **Google domain ownership:** `lowcost-europa.eu` confirmed by Search Console through an additional Dynadot TXT; all existing site/email records preserved. Ownership verification is complete; Google URL inspection still says the homepage is not indexed / unknown.
- **Operator identity supplied by the owner:** individual name, address and fiscal ID were supplied in the conversation. They are deployed privately and rendered only on the authorized legal pages, never committed to source or logs. The loader fails closed if incomplete. Public noindex remains in force until guarded deployment and live acceptance.
- **Preparation only:** draft PR #207 bounds indexing to the canonical hostname, keeps operational routes private, qualifies affiliate links and includes regression tests. Not deployed or merged. Sitemap submission and six indexing requests remain outstanding until legal completion and launch verification.
- **Live offers:** 52 eligible links, 17/10/5/12/8 across the five categories. All 52 HEAD routes return HTTPS affiliate redirects. Three observed prices older than seven days; latest stock observations all UNKNOWN. No stock, checkout-price, delivery or commission guarantee.
- Evidence and continuation: [indexing readiness report](docs/operations/indexing-readiness-20261107.md), [public HTTP audit](docs/operations/indexing-public-audit-20261107.json). Temporary VPS audit workflow removed after completion. No runtime application data or backup deletion.


## Dynadot paid domain readiness — 2026-11-07 (DNS and cutover pending)

- **Última decisão:** endereço principal `https://www.lowcost-europa.eu`; `https://lowcost-europa.eu` deve passar por 301 para WWW após certificado, contacto público `geral@lowcost-europa.eu` no site todo. O Gmail de destino para encaminhamento permanece privado e a ativação não é verificável por DNS; a configuração na Dynadot fica pendente de confirmação. Indexação comercial só depois de certificar todos os gates de lançamento.


- Intended primary domain **lowcost-europa.eu** using **Dynadot DNS**; no Cloudflare. The authoritative DNS preflight [VPS #42405767220](https://github.com/martaxi-boss/VPS/actions/runs/42405767220) confirmed ns1/ns2.dyna-ns.net, but both apex/www A records still point to Dynadot parking **185.53.179.149**, not the OVH VPS **146.59.145.3**.
- Existing Dynadot email MX, SPF, DKIM and DMARC are publicly present and must be preserved. Mail DNS does not certify functional send/receive.
- VPS application live at **fefd5df92753382bb7ad191ee19e38b90d8167a3**; Django active, Nginx config valid, old DuckDNS health PASS. New TLS certificate, vhost, allowed hosts, CSRF origins and primary URL are **NOT YET configured**.
- Source-only domain preparation supplies separate HTTP ACME and eventual HTTPS Nginx configurations and [operational runbook](docs/operations/custom-domain-dynadot-20261107.md). **Do not activate SSL template until certificate issuance and both DNS A records verified.** Keep DuckDNS and noindex until fully checked.

## IP-country storefront language — live staging certified 2026-11-07

- [PR #202](https://github.com/martaxi-boss/lowcost-europa/pull/202) and [PR #203](https://github.com/martaxi-boss/lowcost-europa/pull/203) merged; VPS deployed matching SHA **fefd5df92753382bb7ad191ee19e38b90d8167a3** in [rollout #42404667890](https://github.com/martaxi-boss/VPS/actions/runs/42404667890). Country MMDB in project-local .geoip/; service, backups, HTTPS and noindex PASS.
- Exact rule: public IP country **PT→pt-PT, ES→es, FR→fr, DE→de, GB→en; all others and unresolved→en**. Browser language and an old cookie are ignored on the public storefront when IP mode is enabled. VPN egress IP is treated like any other.
- [VPS six-country QA #42404916518](https://github.com/martaxi-boss/VPS/actions/runs/42404916518) PASS for PT/ES/FR/DE/GB/NL with local requests that supply database-derived public-IP samples. These are **not six independent live VPN connections**. The first provision attempt [#42404168316](https://github.com/martaxi-boss/VPS/actions/runs/42404168316) failed safely on protected data/ directory and rollback passed; isolated .geoip/ fixed it without weakening private data permissions.

Historical reconciliation baseline: 2026-10-03. Most recent verified staging evidence before this source-only update: 2026-10-30.

## GitHub source and hygiene — 2026-11-07 (runtime deployment not yet certified)

- **Integrated source:** GitHub `main` at `d1562eb8458652bdf0a04fa60ee6029a4b60514e` after [PR #196](https://github.com/martaxi-boss/lowcost-europa/pull/196) (professional storefront redesign) and [PR #197](https://github.com/martaxi-boss/lowcost-europa/pull/197) (safe GitHub hygiene). No database schema, automatic publication, DNS, commercial indexing or affiliate integration change was introduced by the visual PR.
- **Source CI:** post-merge [CI #42388935895](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42388935895) SUCCESS, [source-browser Chromium QA #42388935881](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42388935881) SUCCESS (synthetic catalogue; four viewports), [Final audit evidence #42388935902](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42388935902) SUCCESS. The prior branch CI covered 717 Django tests. Passing CI does not prove current VPS SHA or real product photography quality.
- **GitHub hygiene:** tracked generated files blocked by CI, ignore rules for disposable caches and browser output, and guarded merged-PR branch pruning. [#42385458184](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42385458184) cleaned eight provably merged refs; [#42388936280](https://github.com/martaxi-boss/lowcost-europa/actions/runs/42388936280) handled the visual PR ref. Unmerged history was preserved.
- **VPS hygiene:** [#42389097397](https://github.com/martaxi-boss/VPS/actions/runs/42389097397) ran the existing allowlisted cache cleaner, reported NO_ELIGIBLE_CACHE across seven allowed roots, with services unchanged and zero application or DB data deleted. The issue was closed.
- **Verified VPS readback (07/11/2026):** [inventory #42389288194](https://github.com/martaxi-boss/VPS/actions/runs/42389288194) confirmed `/srv/projects/lowcost-europa` at `388860c6a167686a378b89f4282304bce89c25de`, service `active`, and **9 modified tracked files**. At this checkpoint, GitHub source `d1562eb8458652bdf0a04fa60ee6029a4b60514e` was 17 commits ahead; the VPS was not updated. The independent read-only [blob audit #42389467108](https://github.com/martaxi-boss/VPS/actions/runs/42389467108) found eight VPS-local modifications whose blob IDs already equal GitHub `main`; the ninth, `deploy/scripts/offsite-restore-drill.sh`, has a VPS-only blob not available in public Git history. **Do not overwrite, reset or deploy over that backup-recovery script until it is reviewed and securely preserved.** No VPS rollout was attempted. Source-browser CI uses synthetic offers and cannot certify real photography, logged-in Owner interaction or physical Android QA.
- **Commercial controls:** `noindex`, test hostname, legal/operator information and final domain decision remain outside this redesign; do not activate launch or paid campaigns. `main` branch protection is still an administrative task.


## REA FINAL verified live audit and bounded corrections — 2026-10-30

- **Current staged revision verified independently:** GitHub `main` and VPS staging both at `8b8bdaeaeb49f01def64b127f1b0c1459d5cf24e`, clean worktree. REA native MCP process captures [41064710140](https://github.com/martaxi-boss/VPS/actions/runs/41064710140) and [41065936402](https://github.com/martaxi-boss/VPS/actions/runs/41065936402) recorded Django `check`, `check --deploy`, migration-drift checks, PostgreSQL reads, public routes and five categories, HTTP 200, and private-panel login redirects. Latest `main` CI [41042308845](https://github.com/martaxi-boss/lowcost-europa/actions/runs/41042308845) passed 706 Django tests.
- **Catalog reality, not stock guarantee:** 135 active stored offers and 59 public-eligible offers at audit; 53 eligible offers lack independently recorded individual origin. Latest 59/59 observations had `UNKNOWN` availability, although each offer has older `AVAILABLE` evidence and historic price. Five price observations were older than 24h (none older than 7d). Only 2/59 offers had *any* numeric delivery-days evidence; this does not certify the 5-day promise. Data read through REA [41065087404](https://github.com/martaxi-boss/VPS/actions/runs/41065087404), [41065485543](https://github.com/martaxi-boss/VPS/actions/runs/41065485543), [41065936402](https://github.com/martaxi-boss/VPS/actions/runs/41065936402).
- **Queues/hygiene:** 192 pending candidates total: 184 across five operational families and eight historical candidates in `microcorrente-ultrassons` (`RETIRED`). Three operational families remain above the 20-candidate cap. No automatic approval, rejection, origin inference, backlog deletion, or cap increase is authorized. The corrective Owner dashboard work only surfaces factual warnings and archived queue counts; the existing manual decisions remain mandatory.
- **Operations:** last local, offsite and offsite-health backup services exited 0; live restore drill is *not* part of this audit. HTTPS certificate/HTTP redirect/static JS syntax passed in [41066187870](https://github.com/martaxi-boss/VPS/actions/runs/41066187870). REA [41065087404](https://github.com/martaxi-boss/VPS/actions/runs/41065087404) saw no HSTS or CSP response headers. The staging environment explicitly set `DJANGO_SECURE_HSTS_SECONDS=0` in [41066856729](https://github.com/martaxi-boss/VPS/actions/runs/41066856729); a short, opt-out production default in source does not modify that runtime override until deployed/configured.
- **Limits:** this audit is not a penetration test, physical Android test, authenticated Owner acceptance, external AliExpress warehouse/SKU confirmation, or end-to-end commission attribution. GitHub `main` still has `protected=false`; protection requires separate GitHub administration. The final domain, public indexing, Meta ad changes and commercial GO LIVE remain OFF.


## REA FINAL corrective quality and hygiene — 2026-10-30

- **Verified deployed baseline:** GitHub main and staging VPS both reported application revision `28c998e88bb723424c8ed36d4ba93904339ec877` during [VPS Actions 41019784552](https://github.com/martaxi-boss/VPS/actions/runs/41019784552). Pinned host, backups, Django checks, migration plan, local readiness, DuckDNS HTTPS/noindex and private login checks passed. Automated Chromium desktop/mobile staging checks reported 15/15, zero errors.
- **Baseline security:** [GitHub Actions 41019656392](https://github.com/martaxi-boss/lowcost-europa/actions/runs/41019656392) passed pip-audit and Bandit; baseline CI passed. The original REA FINAL in VPS performed its own read-only frontend scan in [Actions 41041261678](https://github.com/martaxi-boss/VPS/actions/runs/41041261678); JavaScript syntax was parsed without errors, but semantic coverage is partial. This is not a Python/Django penetration test.
- **Corrective source changes:** [PR #184](https://github.com/martaxi-boss/lowcost-europa/pull/184) bounds the historical observations fetched by the storefront while preserving original PostgreSQL facts; makes missing individual ship-from evidence and paused candidate queues visible in the private owner dashboard; preserves human-only candidate decisions; adds accurate seller-side stock/origin copy; and widens the existing security-audit workflow to application, configuration, deployment, test and workflow changes. No new server, MCP, provider, migration or third-party analytics is introduced.
- **Evidence boundary:** the deployed SHA above predates PR #184. Its new code must not be described as deployed until a matching, successful staging rollout has been independently observed. A green source CI is not itself a deployment.
- **Remaining external dependencies:** GitHub main branch protection requires repository administration; individual seller SKU/warehouse truth is not provided reliably by the available AliExpress Affiliate API; physical-device and authenticated Owner scenario acceptance, Meta server credentials/report freshness and off-VPS Restic recovery-secret custody require real operational verification. Do not auto-approve/reject products or invent shipping origins to clear these gates.
- **Commercial controls:** final commercial domain, legal/operator launch gates, indexing, Search Console, Meta campaign changes and public GO LIVE remain outside this corrective work; DuckDNS and `noindex` remain the staging baseline.

## REA safe stock and backlog improvement — 2026-10-28 (latest verified)

- **Application revision installed on existing VPS:** `a21ca6d6a09f8d147bc072da7686075b0123d960` from prior `b19fe804c05cf81cf340cce4cc27d0816f3dfaa3`. [VPS Actions 40678609876](https://github.com/martaxi-boss/VPS/actions/runs/40678609876) **SUCCESS** at 11:16 UTC. Checks observed: pinned SSH host key, exact clean base/target, valid recent local/offsite backup, Django/check --deploy, no migrations, login throttle and affiliate-first-link guard, new STOCK_REVIEW_GUARD, 5 families, local readiness and external HTTPS/noindex. Temporary VPS workflow branch deleted.
- **Source code/CI:** [PR #173](https://github.com/martaxi-boss/lowcost-europa/pull/173) (merged application SHA above), [CI 40677845712](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40677845712) **SUCCESS** after import-order-only formatting corrections. Exact staging rollout authorized by [PR #174](https://github.com/martaxi-boss/lowcost-europa/pull/174), whose CI also passed. No migrations, config, dependency, DNS, SEO or external marketing edits.
- **Conservative listing evidence:** a product-detail title/URL does **not** prove stock. A valid detail with no explicitly affirmative availability now records `UNKNOWN` (with factual metadata) and does not deactivate; `AVAILABLE` requires recognized affirmative listing status; explicit `sold out`/`out of stock` or known dead item status deactivates. Seller SKU, selected origin/warehouse and real-time inventory are not certified by the current affiliate API.
- **Hourly maintenance fairness:** batch remains 10. With both lanes nonempty, oldest 6 eligible public listings and oldest 4 private active listings are checked each run. Spare quota is reassigned to available candidates; no duplicates or automated reactivation. Existing external API lock/cadence and fail-closed 429 behavior unchanged.
- **Human queue review support:** existing authenticated storefront `?gestao=rever` now explains paused weekly discovery for family queues at >=20, displays the minimum number of manual decisions to restart and offers oldest/recent sort. Default on a blocked queue is oldest. No candidate statuses, placements or approvals are mutated by this GET-only view.
- **Prior read-only queue baseline** [40673904816](https://github.com/martaxi-boss/VPS/actions/runs/40673904816) (before the change): cavitação 2, hidrodermoabrasão 40, pressoterapia 39, HIFU 4, diodo/laser 101 PENDING: 194 total, 3/5 family discoveries cap20 blocked. These are not a claim of new post-deploy counts. Owner must decide per listing to lower below 20; no auto rejection/approval.
- **Outstanding gates:** physical Android and authenticated Owner end-to-end visual acceptance, GitHub main branch protection (still unprotected as last observed), Off-VPS Restic recovery credential custody, exact SKU and origin proof where provider lacks authoritative data. Five allowed ship-from countries remain PL,CZ,FR,ES,DE as composite Owner attestation (no auto origin guess). Staging DuckDNS and noindex remain; commercial launch, domain switch, SEO and Meta changes are not authorized.

## REA availability and five-origin audit — 2026-10-28 (latest)

- **Staging deployment:** exact application code `b19fe804c05cf81cf340cce4cc27d0816f3dfaa3` installed over `2cf3487c` by [VPS Actions 40675018884](https://github.com/martaxi-boss/VPS/actions/runs/40675018884), **SUCCESS**. Pinned SSH host, recent local/offsite backups, clean revision, Django checks, no migration drift, first-affiliate-link guard, five family pages, local readiness, HTTPS/noindex external checks **PASS**. One-use VPS workflow branch removed. No DNS, indexing, advertising, publication, checkout or catalog DB changes.
- **Official AliExpress destination-field fix:** [PR #170](https://github.com/martaxi-boss/lowcost-europa/pull/170) with passing CI [40674274624](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40674274624) and main CI, fixes `aliexpress.affiliate.productdetail.get` to use documented `country=PT`; search still uses documented `ship_to_country=PT`. Provider docs: [detail API 48595](https://developer.alibaba.com/docs/api.htm?apiId=48595), [search API 45803](https://developer.alibaba.com/docs/api.htm?apiId=45803). No official automatic ship-from filter is declared by the current affiliate search method.
- **Verified VPS read-only status at 2026-10-28 10:36 UTC:** [Actions 40673496747](https://github.com/martaxi-boss/VPS/actions/runs/40673496747) **SUCCESS** (prior to this staging patch): 134 total Offers, 134 `is_active`, 0 inactive; 59 eligible for public display, of which latest observation 55 `AVAILABLE`, 4 `UNKNOWN`, 0 `UNAVAILABLE`; all 59 observed within previous 24 hours. Hourly maintenance active, last run 09:51:52 UTC exited 0; weekly discovery active, last run 2026-10-26 23:40:29 UTC exited 0. **AVAILABLE is technical detail evidence (product ID/title or URL), NOT a verified seller SKU/stock quantity guarantee.** Transient/unknown API observations must not cause unfounded deactivation.
- **Origin provenance:** five mandatory permitted origins PL/CZ/FR/ES/DE remain a composite Owner approval/revalidation attestation. In 59 eligible offers: 6 `ship_from_country=PL`, **53 NULL**, 0 other individually recorded origin; the missing individual field is allowed by the existing catalog constitution and is *not* evidence of forbidden origin. It does mean automated independent origin-per-listing verification is **unavailable**. The supported official Affiliate search API does not have a trustworthy ship-from filter; do not infer warehouse from title/seller/currency/ETA.
- **Queue pressure and weekly discovery:** [Actions 40673904816](https://github.com/martaxi-boss/VPS/actions/runs/40673904816) **SUCCESS**. 194 total pending. Cavitação/RF: 2 pending/18 public (runs); Hydrodermoabrasão: 40 pending/13 public (weekly cap20 prevents more search); Pressoterapia: 39/6 (blocked); HIFU: 4/13 (runs); Diodo/Laser: 101/9 (blocked). Three of five product **families** are paused at cap20; product families are not ship-from countries. Existing candidates cannot be silently rejected/deleted/approved to force the cap open.
- **Current factual-availability policy:** observed seller-unavailable status or unambiguous withdrawn-item error deactivates `is_active`; public listing and `/go/` then fail closed. Unconfirmed, unavailable stock by SKU, source API unknown values, and transient failures do **not** prove that an item is gone. The published store may therefore still show a product later unavailable in a seller-selected variant: no claim of 100% stock coverage.
- **Commercial gates unchanged:** `https://lowcost-europa.duckdns.org` staging only, robots and header noindex, public indexing/commercial launch remain OFF. No third-party stock data provider, product approval/publication, deletion/rejection, or automatic country inference introduced. Issue [#151](https://github.com/martaxi-boss/lowcost-europa/issues/151) retains the honest remaining Owner and governance gates.

## Final technical follow-up — 2026-10-28, REA 6.8.0

- **Remaining affiliate import path fixed:** [PR #167](https://github.com/martaxi-boss/lowcost-europa/pull/167) merged at application commit `2cf3487c941c77ca489ed543c249192c5ca273e2`. The legacy `import_aliexpress_product()` no longer generates a new affiliate URL or overwrites an already verified URL. New products created through that diagnostic persistence path have a blank affiliate URL. The publication-controlled workflow is unchanged. PR CI [40669879905](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40669879905) and code-main CI [40670128591](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40670128591) **SUCCESS**.
- **Current verified staging code:** `2cf3487c941c77ca489ed543c249192c5ca273e2`. [VPS Actions 40670545125](https://github.com/martaxi-boss/VPS/actions/runs/40670545125) **SUCCESS**: reversible change from `8b350bd0` with verified backups, pinned SSH, exact code, Django check/deploy check, migration drift/plan, private rate-limit guard, importer first-link guard, local readiness, five family pages, external HTTPS and noindex. Temporary deployment ref cleaned. Only existing Lowcost service was restarted; no schema, catalog publication, marketing, DNS or production change.
- **Historical credential-pattern scan:** [Actions 40670799560](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40670799560) **SUCCESS** over all Git-history objects reachable by the fetched refs: 3,065 unique Git objects, 1,060 unique blobs, approximately 8.2 MB of text inspected, 0 matching candidate blobs for supported private-key and known token patterns. 17 binary blobs were not scanned as text, 0 oversized blobs were excluded. This is a known-signature audit, **not a guarantee against all credential leaks**; unknown token formats, external stores and unreachable history remain unverified. The temporary audit branch was deleted.
- **Physical-device acceptance:** REA 6.8.0 `list_adb_devices` found 0 connected Android devices. Real Android/desktop human approval and authenticated Owner click-through still require a separate device/session; automated Chromium 12/12 success is not a substitute.
- **Governance:** GitHub `main` still reports `protected=false` with no active rulesets on 2026-10-28. The connected GitHub tool surface does not provide an administration write action to enable protection; no unverified protection was claimed.
- **Launch gates unchanged:** `lowcost-europa.duckdns.org` remains the test hostname. Nginx/app robots and `robots.txt` remain noindex/disallow. Public indexing, final domain, legal/operator identity, commercial go-live and advertising changes have not been authorized. Also requires Owner confirmation that Restic recovery bootstrap credentials exist outside the VPS.

## Most recent verified staging operations — 2026-10-28

- **Live pilot (existing VPS and DuckDNS test hostname only):** REA static inspection confirmed `/srv/lowcost-europa`; exact live base `eeff80db3d3473a447b79bd5637a70fc4a9b8d7b` was measured by read-only VPS Actions [40663608168](https://github.com/martaxi-boss/VPS/actions/runs/40663608168). The previous rollout [40663295570](https://github.com/martaxi-boss/VPS/actions/runs/40663295570) failed closed before any checkout because an older historical base was assumed, with `ROLLBACK_STATUS=not_needed`. The R2 transition used that independently measured clean base.
- **Deployed and verified application commit:** `8b350bd0cb92492e9d6f031f3472533336acd00d` on `146.59.145.3:/srv/lowcost-europa` from `eeff80db`, via proven pinned-SSH GitHub Actions [40664260730](https://github.com/martaxi-boss/VPS/actions/runs/40664260730). Backup preflight, exact revision, Django checks, migration drift/plan, noindex settings, private login throttle write, static assets, readiness, all five family pages, external HTTPS/robots and Git worktree readback **PASS**. Only the existing Lowcost service was restarted; no catalog/data, DNS, Nginx or other project changed.
- **Public browser regression:** [40664538172](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40664538172) **PASS**, 12/12 page/viewport combinations (home and five families; Chromium desktop and mobile-emulated), 13 checks, zero errors, zero horizontal overflow. [Screenshot and JSON artifact 12805341348](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40664538172/artifacts/12805341348). The test does not authenticate, publish, follow `/go/`, purchase or claim revenue.
- **Independent disaster-recovery drill:** [40664960134](https://github.com/martaxi-boss/VPS/actions/runs/40664960134) **PASS**: Restic offsite snapshot restored into a disposable directory; validated PostgreSQL dump restored into a *temporary* database; Django migration/core catalog tables queried; temporary database dropped and directory removed; `LIVE DATABASE MODIFIED=NO`. Pinned SSH and exact deployed SHA were reverified.
- **Operational observation:** three baseline services and five maintenance/backup timers active; daily backup checksum and `pg_restore --list` passed with backup approx. 6 hours old at preflight, offsite marker approx. 5 hours old. The one-use GitHub Actions task branches were verified deleted. No permanent VPS workflow was added to main.
- **Preserved limitations:** `https://lowcost-europa.duckdns.org` remains test-only; Nginx/app `noindex, nofollow` and `robots.txt Disallow: /` verified; no commercial domain, SEO launch, billing, advertising adjustment or public launch was performed. Remaining Owner/manual items: real physical-device and authenticated Owner flow acceptance, GitHub `main` governance protection (`protected=false` last observed), confirmation that Restic bootstrap credentials are recoverable *off the VPS*, legal/operator contact data, final commercial domain, purchase/commission attribution and explicit commercial launch authorization.

## Addendum — pilot corrections verified 2026-10-28 (without commercial launch)

- **GitHub main:** `bdf27346d7e3b9bb8064c96cc8d5067f5fe4decd` after PR #161 and #162. CI main run [40658869462](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40658869462) **SUCCESS**; the implementation PR runs [40656957589](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40656957589) and [40658555718](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40658555718) also passed.
- Owner/admin password login fails closed when rate-limit state cannot be read or durably written. The private dashboard shows raw outbound OfferClicks over the last 7 days and visible offers without a recent observed `last_seen_at`; these figures are **not buyers, orders, commissions or unique users**.
- Social sharing metadata now includes a factual brand image. This does not enable indexing.
- Candidate approval does **not** generate the first affiliate link: a newly approved Offer remains hidden with promotion status UNKNOWN. The Owner's explicit publication generates and verifies the official AliExpress HTTPS link; unsuccessful generation does not publish. Previously verified links and current visibility are preserved by approval. Maintenance does not generate initial affiliate links for hidden, unlinked Offers.
- **Test-only hostname:** `https://lowcost-europa.duckdns.org` remains the intended pilot domain. Nginx `X-Robots-Tag: noindex, nofollow`, app meta noindex and `robots.txt Disallow: /` remain unchanged. **No SEO indexing, new commercial domain, public launch, campaigns or spending are authorized** by these changes.
- **Runtime evidence boundary:** source CI was not by itself proof of deployment. The separately verified VPS rollout, current deployed SHA, timers, live HTTPS QA and restored offsite snapshot are certified in the latest 2026-10-28 addendum above.
- **Governance boundary:** GitHub `main` reports `protected=false` on 2026-10-28 and no active repository rulesets. This is an outstanding GitHub administration control, not something remedied by CI or by these PRs. Open issue #151 retains real-device and operational acceptance follow-ups.

## Current status — staging certified, human/commercial acceptance pending

- Application corrections, CI and staging rollout are **COMPLETED AND VERIFIED** as of 2026-10-28. Current deployed code: `8b350bd0cb92492e9d6f031f3472533336acd00d`, proven on the existing VPS by Actions `40664260730`. Later commits which contain only control records and documentation do not require another service restart.
- Latest verified main CI for the documentation/control authorization: [40664052344](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40664052344) **SUCCESS**; source code test run [40659389026](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40659389026) **SUCCESS**. Chromium public staging run [40664538172](https://github.com/martaxi-boss/lowcost-europa/actions/runs/40664538172) **PASS**: home and all five families in desktop and mobile-emulated viewports, 12/12 page/viewport checks, zero failures. Independent offsite restore run [40664960134](https://github.com/martaxi-boss/VPS/actions/runs/40664960134) **PASS**.
- No open pull requests at this audit. Issue #151 remains **OPEN** specifically for genuine physical-device, authenticated Owner workflow, independent restore/backup, feedback and security/governance follow-ups.
- Public GitHub repository is not authorization for search indexing, DNS changes or commercial GO-LIVE. Preserve `noindex, nofollow`, human publication controls and sandbox scope.
- Historical headings, counts and infrastructure notes below describe prior snapshots, not a claim that today's runtime equals 2026-09/10 values.

## Addendum — technical pilot revalidation (2026-10-14)

- GitHub repository visibility is **PUBLIC**. This is a repository-access change, **not** permission for commercial GO-LIVE or website indexing.
- **Current integrated application baseline:** `main` commit `ed067409c997daacee7c19d6a8ca36fa98494e82` (PR #152). Older baseline `82ff2d68835bf083de3b4da6ce674ae24631b3c5` below is historical; later documentation-only commits can change the HEAD without changing application code. The live staging revision was independently certified in VPS run `38591194575`.
- Technical pilot improvements are **MERGED and DEPLOYED TO EXISTING STAGING**: verified application Git HEAD `f0d520d31ef6a3aa06ee11f2793be50f75d58a2c` on 2026-10-14 via pinned-SSH VPS run `38591194575`. Earlier `82ff2d68835bf083de3b4da6ce674ae24631b3c5` remains the documented rollback version; later `main` documentation/control descendants do not need a staging restart.
- On merged `main` application commit `ed067409c997daacee7c19d6a8ca36fa98494e82`, GitHub Actions run `38583874116` completed **SUCCESS**: 638/638 Django tests, 6/6 Node image tests, Ruff, Django checks and PostgreSQL migrations.
- Repository/CI tests are green. **The staging rollout has since passed**: actual VPS Git SHA independently verified, Django checks/migration plan/collectstatic/readiness PASS, all five family endpoints HTTP 200, new `/static/storefront/product-images.js` served over HTTPS, homepage meta and Nginx headers `noindex, nofollow`, robots `Disallow: /` (VPS Actions `38591194575`). Previous HTTP probe `38582509781` predates this deployment. Local backup SHA256 and `pg_restore --list` PASS; recent offsite success marker observed but an independent full restore was not performed in this rollout. Real Android/desktop browser assessment, authenticated Owner workflows and human feedback remain pending.
- Pilot work items/feedback: issue #151. Documentation-hygiene PR #147 was **MERGED** at `4b2a96cbcd3a101e1f65ceea11072d58328195e9` and removed four SHA-identical archived screenshots. Neither PR #147 nor #152 authorizes commercial launch or performs a VPS deploy.
- Commercial deployment, final domain, public indexing, changes to Owner approval/publication gates and a marketing launch all remain **unauthorized**.


## Completed baseline

- Owner status: completed / fully operational within the accepted project scope.
- Verified GitHub application baseline: `82ff2d68835bf083de3b4da6ce674ae24631b3c5`.
- PR #146 merged on 2026-09-30. PR-head CI runs `36763343523` and `36763348828`: success; accepted closeout: 623 tests.
- Runtime equality was accepted in the prior closeout; this task does not renew live VPS evidence.
- Architecture frozen: Python 3.12, Django 5.2 LTS, PostgreSQL, Gunicorn, Nginx, systemd, OVH.
- Administration: GitHub workflows. Desktop Commander/self-hosted runners are not the current operating path.
- Documentation-only commits advance main without changing/restarting the runtime.

The accepted technical scope stays closed. No new construction, architecture rebuild, public launch or indexing activation follows from this document. Final commercial domain, operator/legal inputs and commercial activation remain separate Owner decisions.

## Catalog and human workflow

`DISCOVERY → FAMILY RELEVANCE → GLOBAL DEDUPE → FAMILY RANKING → PENDING / A REVER → HUMAN APPROVAL → HIDDEN OFFER → HUMAN PUBLICATION → PUBLIC ELIGIBILITY → FACTUAL MAINTENANCE`

Product identity: `(source, external_product_id)`. ProductFamily is durable; OfferFamilyPlacement supplies public family membership. Retired taxonomy and decision/observation/click/move history remain preserved.

Operational family order/public names come from the database. Five operational slugs:

1. `cavitacao-rf-vacuum-corpo`
2. `hydrodermoabrasao-aqua-facial-multifuncoes`
3. `pressoterapia-vacuum-drenagem`
4. `hifu`
5. `diodo-laser-remocao-tatuagens-pigmentacao`

Owner panel: `/painel/`, authenticated staff only. Approval, rejection, revalidation, publication, hiding and family moves remain human actions.

Approval attests delivery to Portugal and ship-from within PL/CZ/FR/ES/DE, verified on the actual listing. Individual country metadata is optional and never fabricated. Approval records the Owner's attestation and a hidden Offer without generating its first affiliate link. New affiliate links are generated through the official AliExpress path only when the Owner explicitly publishes the Offer. Previously verified links and existing editorial visibility remain unchanged on approval. Hourly maintenance does not create an initial affiliate link for hidden unlinked Offers.

Approval is not a positive discovery-learning signal. Semantic rejections and classification moves remain family-isolated; factual/logistics failures do not become semantic rejection signals.

## Public eligibility and lifecycle

Central gate: `apps/catalog/services/public_eligibility.py`.

- `is_active=True`, `owner_hidden=False`, non-empty affiliate URL;
- `affiliate_promotion_status=ELIGIBLE` and non-null `affiliate_promotion_verified_at`;
- non-null `protocol_verified_at`, not in the future.

Protocol age expiry: **NONE**. Time alone never hides an eligible Offer. Ship-from metadata is optional; human attestation remains mandatory. Price/observation availability are separate editorial concerns.

Public placement/publication respects operational families and cap 20 per family. Storefront and `/go/<offer_id>/` share the central gate; ineligible Offers do not redirect or create valid clicks.

Only factual unavailability deactivates Offers. Transient errors/rate limits/insufficient detail do not establish unavailability. Maintenance never renews human protocol, auto-publishes, clears Owner hiding or auto-reactivates inactive Offers.

## Discovery and maintenance

- Weekly discovery: Monday 23:40 UTC, five families sequentially, Persistent=true.
- Creates PENDING candidates only; no auto-approval/publication, final affiliate generation or Offer editorial mutation.
- Weekly intake pauses at 20 pending candidates per family. This is a campaign budget guard, distinct from public cap 20; existing candidates are not deleted.
- Hourly maintenance: scheduled batch 10; command range 1–20; settings fallback 5.
- Shared AliExpress locking/cadence/retries/backoff/jitter/Retry-After/rate-limit breaker remain unchanged.
- Shared state: `/run/lowcost-europa/`; preserve tmpfiles provisioning and PrivateTmp=true.
- HIFU logistics recovery remains paused independently of weekly discovery.

## Accepted storefront

- `VER EQUIPAMENTOS E PREÇOS` → `#familias`.
- Existing five public family names/order preserved.
- `VER PREÇO E COMPRAR NO ALIEXPRESS` → `/go/<offer_id>/` only.
- WhatsApp: `/contactar/whatsapp/` → `351965471236`.
- Public reads use PostgreSQL, not AliExpress. Purchase/payment/order support belongs to the partner.
- OfferClicks are outbound clicks, not sales/commission evidence.

## Infrastructure and evidence boundaries

Owner policy: one OVH VPS, GitHub-hosted workflows, credentials outside source control in the VPS cofre. Historical documents do not authorize paid provider backups or old administration tooling.

Versioned PostgreSQL/Restic scripts, systemd units and regression tests remain recovery implementations. Their presence does not prove active timers or authorize reinstating old backup policy. Current backup health, packages/kernel, systemd state and runtime SHA require live host verification; September snapshots are historical.

Technical closeout did not authorize public launch/indexing. Fail-closed indexing controls remain. No legal/commercial activation is certified by this cleanup.

## Document authority

Read PROJECT_CONSTITUTION.md, PROJECT_STATE.md and AGENTS.md in order. Catalog rules: docs/catalog/CATALOG-CONSTITUTION.md. Architecture: docs/ARQUITETURA-DO-SITE.md.

Phase reports, initial ADRs, old runbooks and QA captures are checkpoint evidence only. They cannot reopen completed tasks, supersede current authorization or restore old rules/infrastructure. See docs/README.md. Git history retains superseded versions.
