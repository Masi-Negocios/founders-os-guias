# Guias Masi Negócios (em teste)

As 25 skills que a Masi Negócios fez a partir dos e-books da Biblioteca, uma por e-book. Cada uma aplica o método do e-book aos dados da empresa de quem pede e termina numa folha com as três próximas ações.

Este pacote está **em teste**. Ele foi separado do Founders OS em 27/11/2026: o Founders OS ficou com as skills que já estavam prontas, e estas ficam aqui até passarem pelo teste.

## Instalar no app do Claude (planos pagos)

1. Abra o Claude e vá em **Customize › Plugins**.
2. Clique em **Add › Add marketplace › Add from a repository**.
3. Cole `Masi-Negocios/founders-os-guias`.
4. Em **Plugins**, clique em **Add** no plugin dos Guias (`founders-os-guias`).
5. Teste: escreva "testar os guias".

## Instalar no Claude Code

```
claude plugin marketplace add Masi-Negocios/founders-os-guias
claude plugin install founders-os-guias@founders-os-guias
```

## Como testar

O roteiro está em [TESTE.md](TESTE.md): o que olhar em cada skill, o que anotar e, para cada uma das 25, o pedido para mandar e o que tem que sair no fim.

## Junto com o Founders OS

Os dois pacotes podem ficar instalados ao mesmo tempo. Algumas skills daqui apontam para uma skill do Founders OS quando o assunto sai do guia (por exemplo, "use o Diretor Financeiro"). Essa indicação só funciona para quem também tem o Founders OS instalado.

## Publicar versão nova

Altere `version` em `plugins/founders-os-guias/.claude-plugin/plugin.json` a cada release. Sem mudar a versão, quem já instalou não recebe a mudança. Depois de mexer no catálogo, rode `python3 scripts/gerar.py` (gera a skill `testar-guias` e o `TESTE.md`).
