# Lowcost Europa — higienização e alinhamento de 01/12/2026

## Âmbito e evidência executada

Pedido do proprietário: higienizar o Lowcost Europa e alinhar o GitHub com a VPS.
Esta intervenção consolida as cinco montras manuais e corrige resíduos e referências
operacionais comprovados. As adições de produtos anteriores estão no
[procedimento das montras](cavitation-manual-only-availability-20261109.md).

| Etapa | Prova | Resultado observado |
| --- | --- | --- |
| Inventário de produção | [VPS #46674795015](https://github.com/martaxi-boss/VPS/actions/runs/46674795015) | Sucesso, 15:05 UTC/Lisboa; fonte, catálogo, serviços, caches e backups inventariados |
| Limpeza delimitada | [VPS #46676556502](https://github.com/martaxi-boss/VPS/actions/runs/46676556502) | Sucesso, 15:14 UTC/Lisboa; cache removida, backups arquivados e dados preservados |

Ambas as operações usaram a fonte `458907a72ea528bfd3684cc76dcadd2854c419c8`,
igual a `origin/main` e ao GitHub no preflight. O transporte foi GitHub Actions
com a ligação SSH existente e a chave do servidor fixada. Não corresponde a
uma nova execução ou certificação do motor Ferrari.

## Catálogo preservado

| Montra | Produtos públicos | Placements | Lugares livres até 20 |
| --- | ---: | ---: | ---: |
| Cavitação | 20 | 20 | 0 |
| Microdermoabrasão | 20 | 20 | 0 |
| Pressoterapia / RF Tecar | 17 | 17 | 3 |
| HIFU / EMS | 17 | 17 | 3 |
| Diodo Laser / Remoção de tatuagens / Pigmentação | 16 | 16 | 4 |
| **Total** | **90** | **90** | **10** |

Os 90 cartões têm 90 ofertas e 90 IDs AliExpress distintos. Todos usam a fonte
manual `ALIEXPRESS_OWNER`, o URL original guardado, título, imagem HTTPS e
observação factual de preço PT/EUR positivo. As quatro famílias retiradas
conservam zero placements. Não existem vínculos residuais de ofertas ocultas
ou inativas para remover nesta ronda.

A base contém 253 ofertas, incluindo o histórico. As leituras foram executadas
em transações PostgreSQL `READ ONLY`; os hashes de todas as ofertas e placements
coincidiram antes e depois da limpeza sob o lock de manutenção. Não houve
publicação, ocultação, reativação, substituição de URLs, refresh de preços ou
chamada à API AliExpress nesta higiene.

As dez páginas de categoria PT/ES responderam 200 com os cartões e referências
de imagem esperados. Os 90 pedidos HEAD a `/go/` devolveram 302, o `Location`
literal guardado e noindex. Não se seguiram os links para o parceiro. As duas
homepages, robots e sitemaps XML/TXT também responderam 200. Estes resultados
provam entrega HTTP nesta execução; não representam medição de ranking,
aceitação de sitemap ou nova contagem de páginas indexadas.

## Limpeza de ficheiros e preservação de recuperação

- **102 ficheiros `.pyc`**, com 624 438 bytes lógicos e 897 024 bytes alocados,
  foram removidos exclusivamente de `apps/` e `config/`. Tinham mais de 24 horas;
  caminho, dispositivo, inode, tamanho e timestamps foram conferidos novamente
  antes da remoção. Symlinks, hardlinks e ficheiros abertos foram rejeitados.
- **13 diretórios de cache comprovadamente vazios** foram removidos por `rmdir`.
- **Cinco pastas de rollback** anteriormente em `.deploy-backups/` foram movidas
  para `private/ops/deploy-backups-archived-20261201`. Os 20 ficheiros, totalizando
  360 531 bytes, mantiveram os respetivos SHA256. O destino privado tem modo 0700.
- A fonte passou de 20 ficheiros não versionados de rollback para
  `git status --porcelain=v1` vazio. Backups da base de dados, ambiente privado,
  dependências e dados históricos foram preservados.

O processo da aplicação manteve o mesmo PID. O checksum do ambiente, o SHA da
fonte, o conteúdo da unidade de relatórios e os hashes do catálogo permaneceram
iguais durante esta etapa. `manage.py check` terminou sem problemas.

## Serviços e backups

A aplicação, Nginx, PostgreSQL e SSH estavam ativos. Estavam habilitados e ativos
os seis timers de relatório afiliado, backup local, disponibilidade das montras,
IndexNow, backup offsite e saúde do backup offsite. Os timers legados de
descoberta semanal e manutenção do catálogo estavam desabilitados e inativos.
Serviços `oneshot` inativos após conclusão com sucesso não foram tratados como
falhas.

Das 17 unidades versionadas, 16 coincidiam com os ficheiros efetivos. A única
diferença era a linha `Description` de `lowcost-europa-affiliate-report.service`:
o GitHub ainda mencionava AliExpress, Meta e Google Search Console, e a VPS
mencionava AliExpress e Meta. O comando `sync_external_metrics` já executa apenas
`sync_affiliate_orders`. Esta alteração corrige a descrição para
`Lowcost Europa private read-only AliExpress affiliate order report`.
Comando, utilizador, ambiente, isolamento e calendário mantêm-se. A aplicação
dessa linha à VPS exige cópia de recuperação, `daemon-reload` e nova comparação
das 17 unidades; não exige reiniciar a aplicação ou executar o relatório.

Existiam 16 dumps locais. O mais recente,
`lowcost-europa-20261201T144857Z.dump`, tinha 588 587 bytes, checksum válido e
índice legível por `pg_restore --list`. O marcador offsite estava presente com
sucesso registado às 03:45:35 UTC/Lisboa. Esta ronda não fez um novo restauro
integral nem uma nova verificação remota do repositório offsite.

## Documentação e branches

O índice deixa de apresentar checkpoints de outubro como instruções correntes
e deixa de ligar para quatro capturas PNG já retiradas. A arquitetura e a
constituição do catálogo passam a distinguir as cinco montras manuais do fluxo
legado, mantendo os documentos históricos. O limite é de 20 placements por
categoria, incluindo ofertas ocultas ou inativas, e os URLs manuais são literais.

A rotina existente `closed-pr-branch-hygiene.yml` passa a reconhecer `ci/`, `qa/`
e `seo-`. Só admite uma branch com PR fechada para `main` e head exato que tenha
sido integrado por uma PR do mesmo repositório. Uma alias fechada sem merge só
é elegível quando partilha exatamente esse SHA integrado; não se infere
ancestralidade a partir do clone superficial.

Antes de retirar uma branch, a rotina cria
`archive/lowcost-hygiene-AAAAMMDD/<nome>` com o SHA original na mesma operação
`git push --atomic`. As leases exigem head inalterado e tag inexistente. Qualquer
tag preexistente preserva a branch; não há sobrescrita nem fallback separado.
Proteção, head e PRs abertas são relidos, e o resultado exige confirmar a tag
correta e a ausência da branch.

| Branch antiga elegível | Prova de integração |
| --- | --- |
| `ci/cavitation-manual-validation-20261109` | PR 260 integrada, head `7f2a53acddc15bd8efa668aaf9feb63b601b9628` |
| `feat/cavitation-manual-only-panel-availability-20261109` | PR 259 fechada; mesmo head exato da PR 260 integrada |
| `qa/seo-ranking-production-browser-20261109` | PR 257 integrada, head `3eb0009afa238e234907d2bbec9dfcd48658dfcb` |
| `seo-hifu-ems-pt-20261113` | PR 286 integrada, head `30fa65e44a591cfae8761bd8f2f454a7386d5998` |

As PRs abertas 267 e 268 e as suas branches são preservadas. Também são
preservadas `fix/remove-windsor-runtime-gsc-20261111`,
`integration/local-only-onto-microdermo-20261111` e
`release/local-counter-stable-20261111`, sem prova suficiente de integração.
O arquivo e remoção efetivos são confirmados pela execução do workflow e pela
leitura das refs após o merge; esta tabela de elegibilidade não é prova de execução.

A correção da rotina passou 26 cenários sobre o JavaScript real e três ensaios
Git locais: arquivo/remoção atómica, rejeição de head avançado e rejeição de tag
divergente. Estes ensaios não substituem o `test` obrigatório da PR protegida.

## Fecho do alinhamento

O commit que inclui este relatório deve passar a CI protegida e ser alinhado
na VPS com guardas do SHA de origem, árvore limpa e lista exata de ficheiros
alterados. `apps/`, `config/`, dependências e `manage.py` mantêm-se iguais.
A única alteração de unidade autorizada é a descrição acima. O alinhamento
não inclui migrações, publicação de catálogo nem reinício da aplicação.

A PR desta intervenção regista o SHA final, CI, execução de alinhamento,
comparação das 17 unidades, refs arquivadas, branches preservadas e remoção dos
workflows temporários do repositório VPS. Esse registo posterior é a prova de
que o commit deste documento foi efetivamente lido na VPS. A publicação do
texto, por si só, não certifica o deployment.
