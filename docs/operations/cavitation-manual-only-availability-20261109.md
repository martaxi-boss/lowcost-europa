# Montras manuais — publicação e proteção de indisponibilidade

Revisão de 01/12/2026. As publicações abaixo têm prova própria na VPS e no site.
As secções de procedimento descrevem o código e os units versionados;
não substituem a verificação dos serviços efetivamente carregados na VPS.

## Categoria 5 — doze produtos acrescentados em 01/12/2026

A [execução VPS #46671680779](https://github.com/martaxi-boss/VPS/actions/runs/46671680779)
acrescentou os 12 links do proprietário às 14:50:59 UTC/Lisboa. A categoria
`diodo-laser-remocao-tatuagens-pigmentacao`, apresentada como
**Diodo Laser / Remoção de tatuagens / Pigmentação**, passou de quatro para
**16 produtos públicos distintos**, com quatro lugares livres até ao limite
de 20 placements.

| Oferta | ID AliExpress | Link original do proprietário | Preço observado EUR |
| --- | --- | --- | --- |
| 305 | 1005013230986707 | https://s.click.aliexpress.com/e/_c35q4YKv | 581,79 |
| 306 | 1005012911316097 | https://s.click.aliexpress.com/e/_c3jnP5YD | 626,55 |
| 307 | 1005013053357886 | https://s.click.aliexpress.com/e/_c4SXbWln | 805,56 |
| 308 | 1005012233654490 | https://s.click.aliexpress.com/e/_c4Dz6i5B | 3061,13 |
| 309 | 1005013045986830 | https://s.click.aliexpress.com/e/_c3O0jOhJ | 696,63 |
| 310 | 1005013054903428 | https://s.click.aliexpress.com/e/_c4VES5Gt | 626,55 |
| 311 | 1005010457579088 | https://s.click.aliexpress.com/e/_c3MOR9zj | 859,26 |
| 312 | 1005013035844517 | https://s.click.aliexpress.com/e/_c3g4Si9J | 626,55 |
| 313 | 1005013381833900 | https://s.click.aliexpress.com/e/_c4L0TiWp | 572,88 |
| 314 | 1005012226107953 | https://s.click.aliexpress.com/e/_c3BLXNxP | 847,18 |
| 315 | 1005012703161841 | https://s.click.aliexpress.com/e/_c2uX0i0z | 644,45 |
| 316 | 1005012874839294 | https://s.click.aliexpress.com/e/_c3q7ASVr | 375,93 |

Os 12 links foram guardados literalmente. Identidade, título, fotografia
e preço foram obtidos pela integração AliExpress existente para PT/EUR.
São observações da execução, não uma garantia de preço final no vendedor,
stock ou prazo de entrega. A deduplicação utiliza o ID AliExpress.

### Preflight, tentativa revertida e repetição

O [preflight #46669749500](https://github.com/martaxi-boss/VPS/actions/runs/46669749500)
encontrou cinco placements, quatro públicos e um associado à oferta 236
já oculta pelo proprietário. Os 12 IDs não tinham qualquer oferta existente.
As consultas dos produtos 1005012911316097 e 1005013045986830 devolveram
`ApiCallLimit`, indicando uma pausa de um segundo. A
[validação isolada #46670155981](https://github.com/martaxi-boss/VPS/actions/runs/46670155981)
confirmou identidade, título, imagem e preço dos dois antes da publicação.

A [primeira tentativa #46670533991](https://github.com/martaxi-boss/VPS/actions/runs/46670533991)
falhou no quinto produto, 1005013045986830, com `CommandError` causado por
`AliExpressAPIError`. O código específico desse erro não foi registado;
não é possível identificá-lo como `ApiCallLimit` com a evidência disponível.
A transação inteira foi revertida. Os quatro comandos anteriores tinham
sido executados dentro da mesma transação e não constituíam publicações
persistidas. O [diagnóstico de leitura #46671056061](https://github.com/martaxi-boss/VPS/actions/runs/46671056061)
confirmou os cinco placements originais, nenhuma das 12 ofertas novas
persistida, a oferta oculta preservada e identidade, título, imagem e preço
válidos do quinto produto.

A nova execução manteve uma transação única para a limpeza e as 12 adições,
com cinco segundos entre comandos e o cliente AliExpress existente.
O workflow permitiu uma única repetição por produto apenas para o código
`ApiCallLimit` com prazo explícito dentro dos limites da configuração.
Ocorreram exatamente duas pausas, nos produtos 1005013230986707 e
1005013035844517: a API indicou um segundo e foram aguardados 10 segundos
antes da única repetição de cada um. A segunda tentativa de cada produto
passou. A repetição adicional do workflow não abrangia erros de autenticação,
HTTP 429 tipado, estado de execução ou erros genéricos. Estes limites
temporários não foram usados como prova de indisponibilidade.

### Higienização e verificação

A transação removeu apenas o placement 185. A oferta 236 e o respetivo
histórico continuam guardados. Os quatro placements públicos anteriores,
as cinco ofertas anteriores e os placements das restantes categorias foram
preservados. Cavitação e Microdermoabrasão conservam 20 placements cada;
Pressoterapia e HIFU / EMS, 17 placements cada.

A execução final confirmou backup novo validado por checksum, 16 cartões
nas páginas base/PT/ES, 12 imagens e preços novos no HTML, 16 encaminhamentos
`HEAD` 302 com `Location` exato e `noindex`, a oferta oculta com 404 e zero
aumento dos cliques das novas ofertas durante os testes.

O Chrome desktop confirmou os 16 cartões e todas as 16 fotografias
carregadas na [página PT da categoria](https://www.lowcost-europa.eu/pt/products/diodo-laser-remocao-tatuagens-pigmentacao/),
depois de percorrer as imagens com carregamento diferido. As dimensões
das 12 novas, pela ordem da tabela, foram 1254×1254, 2048×2048, 1254×1254,
2000×2000, 800×800, 2000×2000, 2000×2000, 2000×2000, 1000×1000,
2000×2000, 2000×2000 e 750×750. A verificação visual não efetuou cliques
afiliados.

O código executado foi `b787b52e13293b97d8775b25300798cda01f85fc`,
igual ao GitHub no preflight. Fonte versionada limpa, ambiente privado e
serviço preservados. Esta atualização é documental; o alinhamento do seu
commit final exige leitura própria na VPS. A execução utilizou GitHub
Actions e a ligação SSH existente, sem nova certificação Ferrari.

## Categoria 4 — sete produtos acrescentados em 01/12/2026

A [execução VPS #46664605236](https://github.com/martaxi-boss/VPS/actions/runs/46664605236)
acrescentou os sete links do proprietário às 14:12 UTC/Lisboa. A categoria
`hifu`, apresentada como **HIFU / EMS**, passou de 10 para **17 produtos
públicos distintos**, com três lugares livres até ao limite de 20 placements.

| Oferta | ID AliExpress | Link original do proprietário | Preço observado EUR |
| --- | --- | --- | --- |
| 294 | 1005008373871545 | https://s.click.aliexpress.com/e/_c3kDBEiD | 626,54 |
| 295 | 1005007675284539 | https://s.click.aliexpress.com/e/_c3qHlwsV | 1383,79 |
| 296 | 1005013090129881 | https://s.click.aliexpress.com/e/_c37alB3J | 417,53 |
| 297 | 1005011982356924 | https://s.click.aliexpress.com/e/_c3ju7s4d | 2180,85 |
| 298 | 1005013108127902 | https://s.click.aliexpress.com/e/_c2zgTO8N | 608,64 |
| 299 | 1005007584825922 | https://s.click.aliexpress.com/e/_c4VTxHw9 | 570,33 |
| 300 | 1005012956646462 | https://s.click.aliexpress.com/e/_c4q4AFmd | 751,85 |

Os sete links foram guardados literalmente. Identidade, título, fotografia
e preço foram obtidos pela integração AliExpress existente para PT/EUR.
São observações da execução, não uma garantia de preço final no vendedor,
stock ou prazo de entrega. A deduplicação utiliza o ID AliExpress: os títulos
iguais das ofertas 294/295 e 229/297, com IDs diferentes, não foram tratados
como prova de duplicação. A publicação manual respeita a escolha HIFU/EMS
do proprietário e não utiliza o perfil de descoberta legado para rejeitar EMS.

O [preflight #46664099367](https://github.com/martaxi-boss/VPS/actions/runs/46664099367)
encontrou 11 placements, 10 públicos e um associado à oferta 266 já oculta.
Os sete IDs não tinham qualquer oferta existente. A consulta de detalhe do
segundo produto devolveu `ApiCallLimit`, indicando uma pausa de um segundo.
A [validação isolada posterior #46664322039](https://github.com/martaxi-boss/VPS/actions/runs/46664322039)
confirmou o ID, título, imagem e preço desse produto antes da publicação.
O erro temporário não foi usado como prova de indisponibilidade.

A transação removeu apenas o placement 215. A oferta 266 e o respetivo
histórico continuam guardados. Os 10 placements públicos anteriores, as
11 ofertas anteriores e os placements das restantes categorias foram
preservados. Cavitação e Microdermoabrasão conservam 20 produtos cada;
Pressoterapia conserva 17.

A publicação passou na primeira execução, com backup novo validado por
checksum e uma única transação para a limpeza e as sete adições. Os comandos
foram espaçados por dois segundos, mantendo o cliente existente. Foram
confirmados 17 cartões nas páginas base/PT/ES, sete imagens e preços novos
no HTML, 17 encaminhamentos `HEAD` com `Location` exato, a oferta oculta
com 404 e zero aumento dos cliques das novas ofertas durante os testes.
O navegador confirmou as 17 fotografias carregadas. As dimensões das sete
novas, pela ordem da tabela, foram 800×800, 1080×1080, 2000×2000, 3024×3024,
863×863, 800×800 e 2127×2127.

O código executado foi `866ace67ceb93c3d606e5d91ad31d40dcd67f036`,
igual ao GitHub no preflight. Fonte versionada limpa, ambiente privado e
serviço preservados. Esta atualização é documental; o alinhamento do seu
commit final exige leitura própria na VPS. A execução utilizou GitHub
Actions e a ligação SSH existente, sem nova certificação Ferrari.

## Categoria 3 — cinco adições e dois produtos já presentes em 01/12/2026

A [execução VPS #46660295972](https://github.com/martaxi-boss/VPS/actions/runs/46660295972)
publicou cinco produtos novos às 13:49 UTC/Lisboa. Dos sete links enviados,
dois identificam produtos já públicos; os seus URLs manuais anteriores foram
preservados. A categoria `pressoterapia-vacuum-drenagem`, apresentada como
**Pressoterapia / RF Tecar**, passou de 12 para **17 produtos públicos distintos**,
com três lugares livres até ao limite de 20 placements.

### Produtos novos publicados

| Oferta | ID AliExpress | Link original do proprietário | Preço observado EUR |
| --- | --- | --- | --- |
| 289 | 4000575865530 | https://s.click.aliexpress.com/e/_c4Wc2KrT | 513,35 |
| 290 | 1005013201351335 | https://s.click.aliexpress.com/e/_c2yl5kSt | 895,07 |
| 291 | 1005013371358632 | https://s.click.aliexpress.com/e/_c3ph8sZn | 444,53 |
| 292 | 1005012395714558 | https://s.click.aliexpress.com/e/_c41SVW3b | 359,29 |
| 293 | 1005012819614098 | https://s.click.aliexpress.com/e/_c4cBYRHF | 404,26 |

Os cinco links foram guardados literalmente. Identidade, título, fotografia
e preço foram obtidos pela integração AliExpress existente para PT/EUR.
Os preços são observações da execução, não uma garantia de preço final no
vendedor. Esta validação não certifica stock nem prazo de entrega atual.

### Links recebidos para produtos já públicos

| Oferta preservada | ID AliExpress | Link recebido neste lote | Link manual anterior preservado |
| --- | --- | --- | --- |
| 225 | 1005013222978073 | https://s.click.aliexpress.com/e/_c4qV98wZ | https://s.click.aliexpress.com/e/_c3mf6Dux |
| 260 | 1005013065438120 | https://s.click.aliexpress.com/e/_c4qlYjez | https://s.click.aliexpress.com/e/_c3H4YA7p |

Estes dois inputs não criaram ofertas ou cartões novos e não substituíram os
URLs existentes. A oferta histórica 154, de origem legada `ALIEXPRESS`,
partilha o ID do produto da oferta manual 225; foi preservada integralmente
e continua sem placement nesta categoria. A deduplicação utiliza o ID do
produto: o título igual das ofertas 254 e 293, com IDs AliExpress diferentes,
não foi tratado como prova de duplicação.

### Higienização e verificação

O [preflight #46659570942](https://github.com/martaxi-boss/VPS/actions/runs/46659570942)
encontrou 18 placements, 12 públicos e seis associados a ofertas já ocultas.
A transação removeu apenas os placements 173, 176, 205, 211, 212 e 213.
As ofertas 224, 227, 256, 262, 263 e 264 e os respetivos históricos continuam
guardados. Os 12 placements públicos anteriores, as 18 ofertas anteriores
e os placements das restantes quatro categorias foram preservados.
Cavitação e Microdermoabrasão conservam 20 produtos cada.

A publicação passou na primeira execução, com backup novo validado por
checksum e uma única transação para a limpeza e as cinco adições. Foram
confirmados 17 cartões nas páginas base/PT/ES, cinco imagens e preços novos
no HTML, 17 encaminhamentos `HEAD` com `Location` exato, seis ofertas ocultas
com 404 e zero aumento dos cliques das novas ofertas durante os testes.
O navegador confirmou as 17 fotografias carregadas. As dimensões das cinco
novas, pela ordem da tabela, foram 1536×1536, 792×792, 800×800, 800×800 e
2017×2078.

O código executado foi `ad1ec6c831101d099ce5885f4450755531dccee2`,
igual ao GitHub no preflight. Fonte versionada limpa, ambiente privado e
serviço preservados. Esta atualização é documental; o alinhamento do seu
commit final exige leitura própria na VPS. A execução utilizou GitHub
Actions e a ligação SSH existente, sem nova certificação Ferrari.

## Categoria 2 — vigésimo produto acrescentado em 01/12/2026

A [execução VPS #46656181487](https://github.com/martaxi-boss/VPS/actions/runs/46656181487)
acrescentou o último link fornecido pelo proprietário às 13:26 UTC/Lisboa.
A categoria `hydrodermoabrasao-aqua-facial-multifuncoes` ficou com
**20 produtos públicos distintos**, preenchendo o limite de 20 placements.

| Oferta | ID AliExpress | Link original do proprietário | Preço observado EUR |
| --- | --- | --- | --- |
| 288 | 1005013500835267 | https://s.click.aliexpress.com/e/_c3eOXjPr | 300,75 |

O [preflight #46655908298](https://github.com/martaxi-boss/VPS/actions/runs/46655908298)
confirmou 19 placements públicos, nenhum vínculo residual e um produto novo,
com identificação, título, fotografia e preço PT/EUR verificáveis. A operação
preservou integralmente os 19 placements e ofertas anteriores e os placements
das restantes categorias. Nenhum placement anterior foi removido.

A publicação passou na primeira execução, com backup novo validado por
checksum, 20 cartões nas páginas base/PT/ES, 20 encaminhamentos `HEAD`
exatos e zero aumento dos cliques da nova oferta durante os testes. A fotografia
carregou no navegador com dimensões 2000×2000. O preço é uma observação
dessa execução, não uma garantia de preço final no vendedor.

O código executado foi `96be86707992d512b48bcaacca96dfb52d314a4e`,
igual ao GitHub no preflight. Fonte versionada limpa, ambiente privado e
serviço preservados. Esta atualização é documental; o alinhamento do seu
commit final exige leitura própria na VPS.

## Categoria 2 — complemento de três produtos em 01/12/2026

A [execução VPS #46654409614](https://github.com/martaxi-boss/VPS/actions/runs/46654409614)
acrescentou mais três links do proprietário às 13:16 UTC/Lisboa. Após esse
complemento, a categoria `hydrodermoabrasao-aqua-facial-multifuncoes` ficou
com **19 produtos públicos distintos** e um lugar livre naquela execução.

| Oferta | ID AliExpress | Link original do proprietário | Preço observado EUR |
| --- | --- | --- | --- |
| 285 | 1005011880082104 | https://s.click.aliexpress.com/e/_c3G7LRil | 506,38 |
| 286 | 1005012942136267 | https://s.click.aliexpress.com/e/_c3PgPjxR | 56,04 |
| 287 | 1005012030784706 | https://s.click.aliexpress.com/e/_c3zd54wv | 260,75 |

O [preflight #46654042106](https://github.com/martaxi-boss/VPS/actions/runs/46654042106)
confirmou 16 placements públicos, nenhum vínculo residual e três produtos
novos, distintos e com dados reais para PT/EUR. A publicação preservou
integralmente os 16 placements e ofertas anteriores e os placements das
restantes categorias. Nenhum placement anterior foi removido.

O lote passou na primeira execução, com backup novo validado por checksum.
Foram confirmados 19 cartões nas páginas base/PT/ES, os três novos preços e
imagens no HTML, 19 encaminhamentos `HEAD` exatos e zero aumento dos cliques
dos novos produtos durante os testes. No navegador, as três fotografias
carregaram com dimensões 2000×2000, 1000×1000 e 1000×1000, pela ordem da
tabela. Os preços são observações da execução, não preços finais garantidos.

O código executado foi `d9415bc4715b2528ed1d9f447183e83b0884623a`,
igual ao GitHub no preflight. Fonte versionada limpa, ambiente privado e
serviço preservados. Esta atualização é documental; o alinhamento do seu
commit final exige leitura própria na VPS.

## Categoria 2 — lote inicial de oito produtos em 01/12/2026

A [execução VPS #46652536120](https://github.com/martaxi-boss/VPS/actions/runs/46652536120)
acrescentou os oito links seguintes numa transação única, às 13:05 UTC/Lisboa,
à categoria `hydrodermoabrasao-aqua-facial-multifuncoes`. Os dados foram
obtidos pela integração AliExpress existente para PT/EUR.

| Oferta | ID AliExpress | Link original do proprietário | Preço observado EUR |
| --- | --- | --- | --- |
| 277 | 1005013055782696 | https://s.click.aliexpress.com/e/_c4CDN8RT | 1112,74 |
| 278 | 1005011608553390 | https://s.click.aliexpress.com/e/_c3HV8OvX | 521,39 |
| 279 | 1005013392474041 | https://s.click.aliexpress.com/e/_c2RGHzLB | 644,45 |
| 280 | 1005013505296224 | https://s.click.aliexpress.com/e/_c38pmrYh | 145,60 |
| 281 | 1005013230818515 | https://s.click.aliexpress.com/e/_c4XmOTFJ | 1057,24 |
| 282 | 1005008833932595 | https://s.click.aliexpress.com/e/_c4rSwngh | 353,39 |
| 283 | 1005013492311233 | https://s.click.aliexpress.com/e/_c3AbyCap | 301,91 |
| 284 | 1005013599388443 | https://s.click.aliexpress.com/e/_c4EvksZR | 266,05 |

São observações dessa execução, não preços finais garantidos. O
[preflight #46651450879](https://github.com/martaxi-boss/VPS/actions/runs/46651450879)
identificou oito produtos novos e distintos, 16 vínculos na categoria e oito
produtos públicos. Foram removidos apenas os vínculos 164, 167, 168, 170,
192, 193, 194 e 197, correspondentes às ofertas já ocultas 215, 218, 219,
221, 243, 244, 245 e 248. As ofertas e os respetivos históricos foram
preservados. Os oito produtos públicos anteriores e os vínculos das outras
quatro categorias ficaram inalterados. Resultado: **16 vínculos / 16 produtos
públicos distintos**, com quatro lugares livres até ao limite de 20.

A [primeira tentativa #46651823650](https://github.com/martaxi-boss/VPS/actions/runs/46651823650)
falhou com `CommandError` no quarto produto e reverteu a transação inteira.
Os três comandos anteriores tinham sido executados dentro da mesma transação;
não constituíam publicações persistidas. O
[diagnóstico de leitura #46652428225](https://github.com/martaxi-boss/VPS/actions/runs/46652428225)
confirmou o estado original, nenhuma das oito ofertas novas persistida e
resolução/ID/título/imagem/preço válidos do quarto produto. A repetição completa
passou. A mensagem inicial não permite determinar a causa específica da
falha; não foi usada como prova de indisponibilidade.

O run final confirma backup novo com checksum, páginas base/PT/ES com 16
cartões, oito imagens e preços no HTML, 16 redirecionamentos `HEAD` exatos,
oito ofertas ocultas com 404 e zero aumento dos cliques dos novos produtos
durante os testes. A inspeção no navegador confirmou as 16 fotografias
carregadas. As dimensões das oito novas, pela ordem da tabela, foram:
2000×2000, 2048×2048, 2000×2000, 1000×1000, 800×800, 1000×1000,
1000×1000 e 1000×1000.

O código executado foi `8119bcc7228eaa9aa2bd0ff0b6a59a603378b3a1`,
igual ao GitHub no preflight. Fonte versionada limpa, ambiente privado e
serviço preservados. Esta atualização é documental; o alinhamento do seu
commit final exige leitura própria na VPS.

## Categoria 1 — publicação verificada em 01/12/2026

A [execução VPS #46648869227](https://github.com/martaxi-boss/VPS/actions/runs/46648869227)
acrescentou os quatro links seguintes numa transação única, às 12:43 UTC/Lisboa.
Os dados comerciais foram obtidos pela integração AliExpress existente para PT/EUR.

| Oferta | ID AliExpress | Link original do proprietário | Preço observado EUR |
| --- | --- | --- | --- |
| 270 | 1005013136878071 | https://s.click.aliexpress.com/e/_c3GIouPF | 154,51 |
| 271 | 1005013028885344 | https://s.click.aliexpress.com/e/_c4lYZ8J3 | 1 230,50 |
| 272 | 1005013191340968 | https://s.click.aliexpress.com/e/_c3KMBKDn | 2 273,29 |
| 273 | 1005011696780406 | https://s.click.aliexpress.com/e/_c38w5fTP | 122,09 |

São observações dessa execução, não preços finais garantidos. O quarto produto
teve uma resposta de erro inicial; a [consulta seguinte #46648202093](https://github.com/martaxi-boss/VPS/actions/runs/46648202093)
devolveu ID, título, imagem e preço corretos, confirmados de novo na publicação.
Não foi classificado como indisponível por causa desse erro transitório.

O [preflight #46647844100](https://github.com/martaxi-boss/VPS/actions/runs/46647844100)
encontrou 20 vínculos e 16 ofertas públicas. Foram removidos apenas os vínculos
144, 145, 146 e 156, correspondentes às ofertas já ocultas 195, 196, 197 e 207.
As ofertas e os respetivos históricos não foram apagados. Os 16 produtos
públicos anteriores e as restantes quatro categorias ficaram preservados.
O resultado foi **20 vínculos / 20 produtos públicos distintos**.

O run confirma backup novo com checksum, páginas base/PT/ES com 20 cartões,
quatro imagens e preços no HTML, 20 redirecionamentos `HEAD` com `Location`
exato, quatro ofertas ocultas a devolver 404 e zero aumento dos cliques dos
novos produtos durante os testes. A inspeção posterior no navegador confirmou
as quatro fotografias carregadas: 1000×1000, 2000×2000, 832×829 e 2048×2048.

O código executado foi `68bc3c4a2921a0db31d29fad6446234a733d1229`, igual ao
GitHub no preflight. A árvore versionada estava limpa antes e depois;
ambiente privado e serviço foram preservados. Esta prova não equivale a uma
nova certificação Ferrari, auditoria SEO geral ou verificação de todos os timers.

## Histórico de 09/11/2026

A implementação inicial era limitada a Cavitação. Os 17 links originais foram
registados como publicados, sem regeneração, na execução
[VPS #42700105054](https://github.com/martaxi-boss/VPS/actions/runs/42700105054).
Essa contagem é histórica, não a contagem atual da categoria.

As instruções antigas de lote 5, timer de duas horas e confirmação de
indisponibilidade entre 3 horas e 7 dias foram substituídas pelo comportamento
versionado descrito abaixo. Não as reutilizar para configurar produção.

## Âmbito atual das montras manuais

[`manual_storefront.py`](../../apps/catalog/services/manual_storefront.py)
declara cinco categorias manuais:

- `cavitacao-rf-vacuum-corpo`;
- `hydrodermoabrasao-aqua-facial-multifuncoes`;
- `pressoterapia-vacuum-drenagem`;
- `hifu`;
- `diodo-laser-remocao-tatuagens-pigmentacao`.

Os produtos escolhidos pelo proprietário usam `Offer.Source.ALIEXPRESS_OWNER`
e conservam o link afiliado original. A descoberta semanal não pesquisa nem
cria candidatos nestas cinco categorias. A manutenção automática legada
exclui as ofertas manuais e as ofertas antigas associadas a estas categorias.
Não reativar descoberta, aprovação automática ou geração de links.

O painel privado de cada categoria mostra a **MONTRA** e **ELIMINAR DA MONTRA**,
sem os controlos antigos de rever, aprovar, rejeitar, revalidar, mover ou
publicar gerando links; essas operações são recusadas nas categorias manuais.
O POST de ocultação exige autenticação staff e CSRF. Preserva a oferta, o
link original, observações e cliques, mas retira a oferta pública e impede
o encaminhamento em `/go/<id>/`.

O painel privado filtra a fonte `ALIEXPRESS_OWNER`. A consulta pública usa
o critério partilhado de elegibilidade, que também admite ofertas legadas
`ALIEXPRESS` elegíveis. Por isso, a ausência de placements legados residuais
deve ser verificada nos dados e na página pública; não é garantida apenas
pelo nome da categoria ou pela apresentação do painel manual.

## Acrescentar links e higienizar a categoria

Usar o comando existente, uma vez por URL fornecido pelo proprietário:

```bash
python manage.py publish_owner_affiliate_link --family cavitacao-rf-vacuum-corpo 'URL_AFILIADO_ORIGINAL'
```

**Para acrescentar, não usar `--replace-family`: essa opção elimina todos os
placements anteriores da categoria.** `owner_manual_product_intake` pertence
à antiga fila de candidatos e recusa as categorias manuais.

[`publish_owner_affiliate_link.py`](../../apps/catalog/management/commands/publish_owner_affiliate_link.py)
resolve o ID do produto e exige detalhes verificáveis da API para PT/EUR:
ID correspondente, título preenchido e preço EUR positivo. Guarda o URL
fornecido literalmente, sem gerar outro. Não inventar títulos, imagens,
preços, stock ou elegibilidade de comissão quando a consulta falhar.

Antes de publicar um lote, verificar todos os destinos e os placements atuais.
A unicidade da oferta é por `(source, external_product_id)`; a do placement
é por `(offer, product_family)`. Um produto manual já existente com outro
URL é recusado pelo comando, sem substituir o link anterior. Mesmo ID e
mesmo URL reutilizam a oferta e o placement, desde que a oferta seja
publicável e o teste de capacidade permita executar o comando.

O limite é **20 placements por categoria** no comando de publicação,
incluindo placements de ofertas ocultas ou inativas. A capacidade é
verificada antes da pesquisa de uma oferta existente; repetir um link numa
categoria com 20 placements também é recusado. Não confundir esta contagem
com a quantidade de produtos visíveis nem aumentar o limite para ocultar
resíduos. Identificar precisamente os placements residuais antes de qualquer
limpeza, conservar um registo anterior e preservar produtos ativos, URLs
originais, ofertas, observações, cliques e encomendas históricas.

Após a alteração, confirmar a ausência de duplicados por produto na página
pública, os produtos anteriores preservados, o limite e os quatro outros
catálogos inalterados. Para verificar cada encaminhamento sem criar cliques
artificiais, usar `HEAD /go/<id>/` e comparar `Location` com o URL original.

## Preços observados

As ofertas manuais conservam o último preço EUR factual com a sua data
original, mesmo depois de 24 horas. Novas observações apenas de
disponibilidade não apagam esse preço. Após sete dias, a apresentação inclui
um aviso de antiguidade; o preço atual deve ser confirmado no vendedor.
Sem observação válida, não inventar um valor. A referência PT não deve
usar dados ES para simular validação portuguesa; as páginas ES podem usar
evidência ES recente quando ela exista.

O monitor não atualiza preços, títulos, imagens ou links em nenhuma das
cinco categorias. O prazo de 24 horas permanece aplicável às ofertas
automáticas, não às outras quatro montras manuais.

## Monitor de indisponibilidade versionado

Apesar do nome histórico, `monitor_cavitation_availability` verifica
**as cinco categorias manuais**. Não aceita `--family` e não deve ser
executado como se fosse uma higienização exclusiva de Cavitação.

Os units versionados
[`service`](../../deploy/systemd/lowcost-europa-cavitation-availability.service)
e [`timer`](../../deploy/systemd/lowcost-europa-cavitation-availability.timer)
definem lote de **10** ofertas, execução de calendário **a cada 20 minutos**,
atraso aleatório até 30 segundos, arranque após 5 minutos e `Persistent=true`.
O lote seleciona ofertas manuais ativas, não ocultas e com placement numa
dessas categorias, por ordem da verificação PT mais antiga. Isto descreve
os ficheiros GitHub, não confirma que o timer esteja instalado ou ativo.

O serviço usa exclusivamente detalhes do produto na API existente. Nunca
gera links, publica produtos ou reativa ofertas ocultas. O código atual de
[`cavitation_availability.py`](../../apps/catalog/services/cavitation_availability.py)
aplica duas situações:

- **Remoção global definitiva:** mensagem inequívoca de retirada do mercado
  pelo vendedor/plataforma num detalhe de ID correspondente ou numa consulta
  individual permite ocultação no primeiro sinal inequívoco. O estado genérico
  `removed`/`deleted` sem indicar retirada do vendedor é inconclusivo. O índice
  de afiliados não prova retirada do anúncio: mensagens genéricas `not found`,
  `does not exist`, `removed`, `deleted` ou `unavailable` de uma consulta
  falhada ficam pendentes de revisão, nunca provocam ocultação por si sós.
- **Indisponibilidade temporária em Portugal:** exige duas observações
  consecutivas `UNAVAILABLE`, separadas por **pelo menos 20 minutos e no máximo
  6 horas**, obtidas pelo monitor corrigido. Regista-se o estado português sem
  retirar globalmente a oferta partilhada com Espanha. O produto mantém-se na
  rotação automática, e só um estado positivo explícito PT resolve a pendência.
  Dados desconhecidos ou uma observação positiva ES não confirmam restock PT.
  Ocultar apenas por destino exigiria uma seleção explícita de mercado em toda
  a montra, pesquisas e encaminhamento; idioma por si só não prova o destino.

A ocultação global por retirada inequívoca marca `owner_hidden=True` e
`is_active=False`, sem apagar dados ou placements. `UNKNOWN`, falhas de rede/autenticação, API 429, falta de
informação de stock ou discordância de ID não demonstram indisponibilidade
e não provocam remoção por si sós.

A API de afiliados pode omitir stock ou variantes. O monitor regista os
resultados inconclusivos e não certifica disponibilidade integral nem
atribuição de comissões; esta continua dependente do portal AliExpress.

## Verificação do alinhamento com a VPS

Comparar o SHA e o estado dos ficheiros da aplicação com o GitHub. Inspecionar
os units efetivamente carregados, os respetivos caminhos e conteúdos,
`systemctl list-timers` e a última execução antes de afirmar alinhamento.
Ficheiros versionados ou CI verde não provam instalação nem ativação.

Uma correção apenas documental não exige reiniciar a aplicação ou reinstalar
o timer. Se existir divergência funcional comprovada, aplicar só a correção
necessária pelo processo existente, preservando env, segredos, backup,
histórico e projetos vizinhos. Confirmar os URLs públicos PT/ES e os
encaminhamentos esperados com as contagens efetivas da intervenção.

### Cobertura e provas por anúncio (28/12/2026)

O diagnóstico de leitura na infraestrutura cruza o conjunto público e as últimas
observações PT, sem consultar o fornecedor nem revelar links ou dados individuais.
Um lote terminado com sucesso, um cartão visível, uma página HTTP 200, um preço
ou um encaminhamento 302 não certificam que o comprador possa comprar a máquina.
A [API oficial de afiliados](https://developer.alibaba.com/docs/api.htm?apiId=48595)
não documenta inventário por SKU no detalhe. Não confundir uma ausência na rede
de afiliados, um CAPTCHA ou uma indisponibilidade regional com eliminação global.

Na revisão proposta, quando um lote omite vários IDs, a única chamada individual é
repartida pelos anúncios ainda sem verificação individual ou menos recentemente
verificados. Uma indisponibilidade explícita a confirmar tem prioridade dentro da
janela existente. O carimbo individual é apenas uma tentativa, não prova de stock.
Um erro explícito e inequívoco de retirada pelo vendedor/plataforma no detalhe
individual pode ocultar; mensagens genéricas de índice de afiliados, erros de
acesso, quota, transporte ou resposta ambígua nunca o fazem.
O carimbo de revisão regista a primeira resposta inconclusiva e preserva-a
durante falhas transitórias. Uma resposta exata do detalhe resolve a omissão,
não certifica stock por SKU. O painel privado do proprietário e o recibo automático distinguem stock
desconhecido, resposta pendente, pendências com seis horas ou mais e
indisponibilidade confirmada anteriormente só em Portugal, ainda por revalidar.
Não enviam dados individuais adicionais ao fornecedor.
O recibo discrimina detalhes sem estado de stock, sem aumentar o lote ou a cadência.
A alteração só passa a estar ativa na VPS após publicação verificada.
