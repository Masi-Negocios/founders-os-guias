"""Gera, a partir de catalogo.json, a skill testar-guias e o TESTE.md.
Uso: python3 scripts/gerar.py   (na raiz do repositório)"""
import json, os, shutil, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = "founders-os-guias"
GERADA = "testar-guias"
cat = json.load(open(os.path.join(RAIZ, "catalogo.json"), encoding="utf-8"))
pasta_skills = os.path.join(RAIZ, "plugins", PLUGIN, "skills")

# Toda skill do catálogo tem que existir no plugin, e vice-versa: o catálogo não pode mentir.
no_plugin = {d for d in os.listdir(pasta_skills) if os.path.isfile(os.path.join(pasta_skills, d, "SKILL.md"))} - {GERADA}
no_catalogo = {s["id"] for s in cat["skills"]}
if no_plugin != no_catalogo:
    sys.exit(f"Catálogo e plugin divergem. Só no plugin: {sorted(no_plugin - no_catalogo)}. Só no catálogo: {sorted(no_catalogo - no_plugin)}")
areas_invalidas = [s["id"] for s in cat["skills"] if s["area"] not in cat["areas"]]
if areas_invalidas:
    sys.exit(f"Área fora da lista em: {areas_invalidas}")
sem_entrega = [s["id"] for s in cat["skills"] if not s.get("entrega")]
if sem_entrega:
    sys.exit(f"Sem o campo 'entrega' (o roteiro de teste precisa dele): {sem_entrega}")

# Material compartilhado (o guia de voz da Masi) mora uma vez em compartilhado/ e é copiado
# para dentro de cada skill que o declara em "referencias": a skill instalada precisa ter o arquivo.
for s in cat["skills"]:
    for ref in s.get("referencias", []):
        origem = os.path.join(RAIZ, "compartilhado", ref)
        if not os.path.isfile(origem):
            sys.exit(f"{s['id']}: referência compartilhada inexistente: {ref}")
        destino = os.path.join(pasta_skills, s["id"], "references")
        os.makedirs(destino, exist_ok=True)
        shutil.copyfile(origem, os.path.join(destino, ref))

versao = json.load(open(os.path.join(RAIZ, "plugins", PLUGIN, ".claude-plugin", "plugin.json")))["version"]
total = len(cat["skills"])
por_area = [(a, [s for s in cat["skills"] if s["area"] == a]) for a in cat["areas"]]
por_area = [(a, itens) for a, itens in por_area if itens]

linhas = []
for area, itens in por_area:
    linhas.append(f"   **{area}**")
    linhas += [f"   - **{s['nome']}**: {s['paraQue']}" for s in itens]
skill = f"""---
name: {GERADA}
description: Confirma que os Guias da Masi Negócios (pacote em teste) estão instalados e mostra as skills que vêm nele. Use quando o usuário disser "testar os guias", "guias da Masi", "os guias estão funcionando?" ou pedir para ver as skills dos e-books da Masi Negócios.
---

Responda em português, em tom direto e acolhedor:

1. Confirme: "Os Guias da Masi Negócios estão instalados e funcionando (versão {versao}, em teste), com {total} skills feitas a partir dos e-books da Biblioteca." Esse número já desconta esta skill de teste: não reconte as pastas nem corrija o total.
2. Liste as skills por área, uma linha cada:
{chr(10).join(linhas)}
3. Diga que é um pacote em teste e que o que ele achar (o que funcionou, o que travou, o que saiu errado) volta para quem enviou o pacote.
4. Termine com um exemplo de pedido que ele pode fazer agora: "{cat['skills'][0]['exemplo']}"
"""
os.makedirs(os.path.join(pasta_skills, GERADA), exist_ok=True)
open(os.path.join(pasta_skills, GERADA, "SKILL.md"), "w", encoding="utf-8").write(skill)

celula = lambda t: t.replace("|", "/").strip()
T = ["# Roteiro de teste dos Guias", "",
     f"São {total} skills, uma por e-book da Biblioteca Masi Negócios. Um teste por skill: mande o pedido no Claude com os dados de uma empresa de verdade e anote o que saiu.", "",
     "## O que olhar em cada uma", "",
     "1. **Entrou a skill certa?** Ela começa pedindo o contexto da empresa em uma mensagem só e segue pelos passos do guia, um de cada vez.",
     "2. **Chegou na entrega?** No fim tem que sair a folha da coluna \"Tem que sair com\", com as três próximas ações, cada uma com dono e data.",
     "3. **Usou os seus dados?** Onde faltou número, tem que aparecer `[preencher]`. Número inventado é defeito.",
     "4. **Ficou no assunto?** Pedido de outro tema tem que ser apontado para outra skill, não respondido por esta.",
     "5. **Soa como a Masi Negócios?** De dono para dono, frase direta, sem jargão sem explicação.", "",
     "## O que anotar", "",
     "Para cada skill testada: o pedido que você mandou, o que saiu bem, onde travou ou errou, e uma nota de 1 a 5. Mande para quem enviou o pacote.", "",
     "## As skills, por área", ""]
for area, itens in por_area:
    T += [f"### {area}", "", "| Skill | Pedido para mandar | Tem que sair com |", "|---|---|---|"]
    T += [f"| {celula(s['nome'])} | {celula(s['exemplo'])} | {celula(s['entrega'][0].upper() + s['entrega'][1:])} |" for s in itens]
    T.append("")
open(os.path.join(RAIZ, "TESTE.md"), "w", encoding="utf-8").write("\n".join(T).rstrip() + "\n")
print(f"ok: {total} skills, versão {versao}")
