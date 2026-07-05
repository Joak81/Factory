---
paths:
  - "workspace/**"
---

# Regras do Workspace

- Todo o ficheiro criado em `workspace/missoes/` tem de ter o cabeçalho YAML de handoff definido em `docs/convencoes.md` (`missao`, `de`, `para`, `tarefa`, `estado`, `data`, `requer`, `proximo_passo`). Exceção: `missao.md`, que usa o frontmatter próprio (`estado: em-curso | concluida | cancelada`).
- Nomes de entregas: `NN-<de>-para-<para>--<slug>.md`, numerados pela ordem de criação dentro da missão.
- `estado: bloqueado` exige uma secção `## Bloqueio` no corpo, a explicar o que falta e de quem.
- Os agentes só escrevem dentro da pasta da missão que lhes foi atribuída pelo COO.
- Datas em ISO 8601 UTC (usa `date -u +%Y-%m-%dT%H:%M:%SZ` se precisares da hora atual).
