# Fotografias — validação de transferência completa (11/12/2026)

A execução pública VPS #48683481259, no commit 924ecbc, mostrou dois casos diferentes:
- Chrome Linux: ofertas 271 e 315, naturalWidth/naturalHeight de 2000x2000, complete=false, páginas medidas em cerca de 1,4–1,6 s. O teste esperava apenas naturalWidth e fotografava antes de concluir a transferência.
- Chrome nativo no emulador Android: duas imagens de capa em / e /pt/, complete=false e dimensões zero. O limite do teste era 15 s, inferior ao orçamento de recuperação da aplicação.

Correção proposta: as cinco capas de categoria são carregadas diretamente (eager); os cartões das ofertas continuam lazy. O watchdog também cobre imagens eager, não interpreta dimensões dos cabeçalhos como transferência completa e permite apenas uma repetição do URL original (8 s + 12 s). A imagem tardia recupera após placeholder. A auditoria deve aguardar transferência completa e exigir dimensões válidas e ausência de placeholder.

Sem alteração do catálogo, URLs de imagens, preços, links afiliados, dados privados ou serviços externos. Sem proxy ou cópias de imagens. A disponibilidade do CDN continua externa; se falhar realmente, reportar a falha. Exigir CI protegida, publicação do SHA exato e auditoria pública antes de declarar resolvido. Esta nota não certifica a publicação.
