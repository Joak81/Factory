#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Gera o painel da empresa (.company/painel.html) a partir do log de atividade,
das missões do workspace e dos playbooks. Determinístico: mesmo estado → mesmo painel.

Uso: python3 scripts/gerar-painel.py
Raiz do projeto: $CLAUDE_PROJECT_DIR, ou a pasta-mãe da pasta deste script.
"""
import glob
import json
import os
import re
import sys
from datetime import datetime, timezone

try:
    import yaml  # type: ignore
except ImportError:
    yaml = None

RAIZ = os.environ.get("CLAUDE_PROJECT_DIR") or os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# Whitelist: só estes contam como especialistas no painel. Os hooks disparam
# também para subagentes internos do Claude Code (Plan, Explore, ...) — esses
# eventos são ignorados no estado e no feed.
AGENTES = [
    ("hotmart", "Produto · oferta · checkout"),
    ("vturb", "VSL · vídeo de vendas"),
    ("atomicat", "Páginas · funis (acesso real)"),
    ("meta-ads", "Campanhas Meta"),
]
ESPECIALISTAS = {a for a, _ in AGENTES}

ROTULOS_EVENTOS = {
    "agente_iniciado": "iniciou trabalho",
    "agente_terminado": "terminou trabalho",
    "sessao_iniciada": "sessão iniciada",
    "empresa_fundada": "empresa fundada 🏭",
    "painel_gerado": "painel gerado",
    "reuniao": "reunião realizada",
    "afinacao": "afinou o caderno de um agente",
}


def ler_frontmatter(texto):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", texto, re.S)
    if not m:
        return {}
    bloco = m.group(1)
    if yaml is not None:
        try:
            dados = yaml.safe_load(bloco)
            return dados if isinstance(dados, dict) else {}
        except Exception:
            pass
    # Fallback mínimo: linhas "chave: valor" planas (listas ficam como string)
    dados = {}
    for linha in bloco.splitlines():
        m2 = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", linha)
        if m2:
            dados[m2.group(1)] = m2.group(2).split("#")[0].strip() or None
    return dados


def iso(valor):
    """Normaliza datas do frontmatter (str ou datetime do PyYAML) para ISO 8601."""
    if valor is None:
        return None
    if hasattr(valor, "isoformat"):
        return valor.isoformat().replace("+00:00", "Z")
    return str(valor)


def ler_ficheiro(caminho):
    try:
        with open(caminho, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return None


def ler_log(caminho):
    eventos, ignoradas = [], 0
    texto = ler_ficheiro(caminho)
    if texto is None:
        return eventos, ignoradas
    for linha in texto.splitlines():
        linha = linha.strip()
        if not linha:
            continue
        try:
            ev = json.loads(linha)
            if isinstance(ev, dict) and ev.get("ts") and ev.get("evento"):
                eventos.append(ev)
            else:
                ignoradas += 1
        except ValueError:
            ignoradas += 1
    return eventos, ignoradas


def estado_agentes(eventos):
    estados = {a: {"estado": "inativo", "ultima_atividade": None, "desde": None} for a in ESPECIALISTAS}
    for ev in eventos:
        ag = ev.get("agente")
        if ag not in ESPECIALISTAS:
            continue
        if ev["evento"] == "agente_iniciado":
            estados[ag] = {"estado": "a_trabalhar", "ultima_atividade": ev["ts"], "desde": ev["ts"]}
        elif ev["evento"] == "agente_terminado":
            estados[ag] = {"estado": "disponivel", "ultima_atividade": ev["ts"], "desde": None}
    return estados


def ler_missoes():
    missoes = []
    for pasta in sorted(glob.glob(os.path.join(RAIZ, "workspace", "missoes", "*") )):
        if not os.path.isdir(pasta):
            continue
        slug = os.path.basename(pasta)
        texto = ler_ficheiro(os.path.join(pasta, "missao.md")) or ""
        fm = ler_frontmatter(texto)
        m_titulo = re.search(r"^#\s+(?:Missão:\s*)?(.+)$", texto, re.M)
        titulo = m_titulo.group(1).strip() if m_titulo else slug
        marcadas = len(re.findall(r"^\s*-\s*\[[xX]\]", texto, re.M))
        total_caixas = marcadas + len(re.findall(r"^\s*-\s*\[ \]", texto, re.M))

        entregas = []
        for cam in sorted(glob.glob(os.path.join(pasta, "[0-9][0-9]-*.md"))):
            nome = os.path.basename(cam)
            efm = ler_frontmatter(ler_ficheiro(cam) or "")
            m_nome = re.match(r"^(\d+)-(.+)-para-(.+?)--", nome)
            entregas.append({
                "ficheiro": nome,
                "ordem": int(m_nome.group(1)) if m_nome else 0,
                "de": efm.get("de") or (m_nome.group(2) if m_nome else None),
                "para": efm.get("para") or (m_nome.group(3) if m_nome else None),
                "tarefa": efm.get("tarefa"),
                "estado": efm.get("estado") or "desconhecido",
                "data": iso(efm.get("data")),
                "proximo_passo": efm.get("proximo_passo"),
            })
        if total_caixas == 0:
            marcadas = sum(1 for e in entregas if e["estado"] == "concluido")
            total_caixas = len(entregas)
        missoes.append({
            "slug": slug,
            "titulo": titulo,
            "estado": str(fm.get("estado") or "desconhecido"),
            "nota": fm.get("nota"),
            "tarefas_concluidas": marcadas,
            "tarefas_total": total_caixas,
            "entregas": entregas,
        })
    return missoes


def handoffs_pendentes(missoes):
    pendentes = []
    for mis in missoes:
        if mis["estado"] in ("concluida", "cancelada"):
            continue
        for e in mis["entregas"]:
            if e["estado"] != "concluido" or not e["para"] or e["para"] == "ceo":
                continue
            retomada = any(
                seg["ordem"] > e["ordem"] and seg["de"] == e["para"]
                for seg in mis["entregas"]
            )
            if not retomada:
                pendentes.append({
                    "missao": mis["slug"],
                    "ficheiro": e["ficheiro"],
                    "de": e["de"],
                    "para": e["para"],
                    "tarefa": e["tarefa"],
                    "proximo_passo": e["proximo_passo"],
                    "desde": e["data"],
                })
    return pendentes


def ler_playbooks():
    cadernos = {}
    for ag in ESPECIALISTAS:
        texto = ler_ficheiro(os.path.join(RAIZ, "playbooks", f"{ag}.md"))
        if texto is None:
            cadernos[ag] = {"total": 0, "preenchidas": 0, "seccoes": []}
            continue
        partes = re.split(r"^##\s+", texto, flags=re.M)[1:]
        seccoes = []
        for parte in partes:
            linhas = parte.splitlines()
            titulo = linhas[0].strip()
            corpo = "\n".join(linhas[1:])
            corpo = re.sub(r"<!--.*?-->", "", corpo, flags=re.S)
            seccoes.append({"titulo": titulo, "preenchida": bool(corpo.strip())})
        cadernos[ag] = {
            "total": len(seccoes),
            "preenchidas": sum(1 for s in seccoes if s["preenchida"]),
            "seccoes": seccoes,
        }
    return cadernos


def ultimas_entregas(missoes):
    ultimas = {}
    for mis in missoes:
        for e in mis["entregas"]:
            de = e["de"]
            if de not in ESPECIALISTAS:
                continue
            chave = (e["data"] or "", mis["slug"], e["ordem"])
            if de not in ultimas or chave > ultimas[de][0]:
                ultimas[de] = (chave, {
                    "ficheiro": e["ficheiro"], "estado": e["estado"], "missao": mis["slug"],
                }, e["tarefa"])
    return {de: {"entrega": v[1], "tarefa": v[2]} for de, v in ultimas.items()}


def montar_dados():
    eventos, ignoradas = ler_log(os.path.join(RAIZ, ".company", "log", "atividade.jsonl"))
    estados = estado_agentes(eventos)
    missoes = ler_missoes()
    cadernos = ler_playbooks()
    ultimas = ultimas_entregas(missoes)
    agora = datetime.now(timezone.utc)
    hoje = agora.strftime("%Y-%m-%d")

    agentes = []
    for ag, papel in AGENTES:
        est = estados[ag]
        ult = ultimas.get(ag, {})
        agentes.append({
            "id": ag,
            "papel": papel,
            "estado": est["estado"],
            "ultima_atividade": est["ultima_atividade"],
            "desde": est["desde"],
            "ultima_tarefa": ult.get("tarefa"),
            "ultima_entrega": ult.get("entrega"),
            "playbook": cadernos[ag],
        })

    feed = []
    for ev in reversed(eventos):
        ag = ev.get("agente") or "coo"
        if ev["evento"] in ("agente_iniciado", "agente_terminado") and ag not in ESPECIALISTAS:
            continue
        feed.append({
            "ts": ev["ts"],
            "agente": ag,
            "evento": ev["evento"],
            "texto": ROTULOS_EVENTOS.get(ev["evento"], ev["evento"]),
        })
        if len(feed) >= 20:
            break

    pendentes = handoffs_pendentes(missoes)
    trabalharam_hoje = {
        ev.get("agente") for ev in eventos
        if ev.get("agente") in ESPECIALISTAS and str(ev.get("ts", "")).startswith(hoje)
    }
    return {
        "gerado_em": agora.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "resumo": {
            "agentes_hoje": len(trabalharam_hoje),
            "missoes_em_curso": sum(1 for m in missoes if m["estado"] == "em-curso"),
            "missoes_concluidas": sum(1 for m in missoes if m["estado"] == "concluida"),
            "handoffs_pendentes": len(pendentes),
            "linhas_log_ignoradas": ignoradas,
        },
        "coo": {"papel": "Orquestração e síntese", "estado": "ativo", "tarefa": "Geração do painel"},
        "agentes": agentes,
        "missoes": [{k: m[k] for k in ("slug", "titulo", "estado", "nota", "tarefas_concluidas", "tarefas_total")} for m in missoes],
        "handoffs_pendentes": pendentes,
        "feed": feed,
    }


def registar_painel_gerado():
    caminho = os.path.join(RAIZ, ".company", "log", "atividade.jsonl")
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    linha = {
        "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "evento": "painel_gerado",
        "agente": "coo",
        "sessao": None,
    }
    try:
        with open(caminho, "a", encoding="utf-8") as f:
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    except OSError:
        pass


PAGINA = """<title>Fábrica — Painel da Empresa</title>
<style>
  :root {
    --bg: #F6F8F7; --surface: #FFFFFF; --ink: #1B2422; --ink-2: #5A6663;
    --line: #E1E7E4; --accent: #0E6E63; --accent-soft: #E3F0EE; --accent-ink: #FFFFFF;
    --ok: #1F7A34; --ok-soft: #E4F2E6; --info: #2563A8; --info-soft: #E7EFF8;
    --idle: #6B7572; --idle-soft: #EDEFEE; --warn: #8A5A00; --warn-soft: #F6EDDD;
  }
  @media (prefers-color-scheme: dark) {
    :root {
      --bg: #101413; --surface: #1A201E; --ink: #E8ECEA; --ink-2: #9CA8A4;
      --line: #2A322F; --accent: #4FB3A5; --accent-soft: #1C2E2B; --accent-ink: #0D1412;
      --ok: #5CBF6E; --ok-soft: #1C2C1F; --info: #7FB2E5; --info-soft: #1B2734;
      --idle: #8A938F; --idle-soft: #222826; --warn: #E3B764; --warn-soft: #2E2718;
    }
  }
  :root[data-theme="light"] {
    --bg: #F6F8F7; --surface: #FFFFFF; --ink: #1B2422; --ink-2: #5A6663;
    --line: #E1E7E4; --accent: #0E6E63; --accent-soft: #E3F0EE; --accent-ink: #FFFFFF;
    --ok: #1F7A34; --ok-soft: #E4F2E6; --info: #2563A8; --info-soft: #E7EFF8;
    --idle: #6B7572; --idle-soft: #EDEFEE; --warn: #8A5A00; --warn-soft: #F6EDDD;
  }
  :root[data-theme="dark"] {
    --bg: #101413; --surface: #1A201E; --ink: #E8ECEA; --ink-2: #9CA8A4;
    --line: #2A322F; --accent: #4FB3A5; --accent-soft: #1C2E2B; --accent-ink: #0D1412;
    --ok: #5CBF6E; --ok-soft: #1C2C1F; --info: #7FB2E5; --info-soft: #1B2734;
    --idle: #8A938F; --idle-soft: #222826; --warn: #E3B764; --warn-soft: #2E2718;
  }
  [hidden] { display: none !important; }
  body { background: var(--bg); color: var(--ink); font: 15px/1.55 ui-sans-serif, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; margin: 0; padding: 32px 20px 48px; }
  .wrap { max-width: 1020px; margin: 0 auto; display: flex; flex-direction: column; gap: 28px; }
  header .kicker { font-size: 11.5px; letter-spacing: .14em; text-transform: uppercase; color: var(--accent); font-weight: 650; }
  header h1 { margin: 4px 0 6px; font-size: 26px; font-weight: 700; letter-spacing: -.02em; text-wrap: balance; }
  header .meta { color: var(--ink-2); font-size: 13.5px; font-variant-numeric: tabular-nums; }
  h2 { font-size: 13px; letter-spacing: .12em; text-transform: uppercase; color: var(--ink-2); font-weight: 650; margin: 0 0 12px; }
  .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(186px, 1fr)); gap: 12px; }
  .card { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 14px 16px; display: flex; flex-direction: column; gap: 8px; }
  .card .who { display: flex; align-items: baseline; justify-content: space-between; gap: 8px; }
  .card .nome { font-weight: 700; font-size: 15.5px; }
  .card .papel { color: var(--ink-2); font-size: 12.5px; }
  .pill { display: inline-flex; align-items: center; gap: 6px; font-size: 11.5px; font-weight: 650; letter-spacing: .04em; padding: 3px 9px; border-radius: 999px; white-space: nowrap; }
  .pill .dot { width: 7px; height: 7px; border-radius: 50%; background: currentColor; }
  .pill.ativo   { color: var(--ok);   background: var(--ok-soft); }
  .pill.disp    { color: var(--info); background: var(--info-soft); }
  .pill.inativo { color: var(--idle); background: var(--idle-soft); }
  .pill.ativo .dot { animation: pulse 1.6s ease-in-out infinite; }
  @keyframes pulse { 50% { opacity: .35; } }
  @media (prefers-reduced-motion: reduce) { .pill.ativo .dot { animation: none; } }
  .card .tarefa { font-size: 13px; color: var(--ink); }
  .card .entrega { font-size: 12px; color: var(--ink-2); font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; overflow-wrap: anywhere; }
  .card .quando { font-size: 12px; color: var(--ink-2); font-variant-numeric: tabular-nums; }
  .chip { display: inline-block; font-size: 11px; font-weight: 650; padding: 2px 8px; border-radius: 999px; color: var(--accent); background: var(--accent-soft); }
  .chip.caderno { color: var(--warn); background: var(--warn-soft); }
  .chip.caderno.cheio { color: var(--ok); background: var(--ok-soft); }
  .duo { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
  @media (max-width: 720px) { .duo { grid-template-columns: 1fr; } }
  .panel { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 16px 18px; }
  .tablewrap { overflow-x: auto; }
  table { border-collapse: collapse; width: 100%; font-size: 13.5px; }
  th { text-align: left; font-size: 11.5px; letter-spacing: .08em; text-transform: uppercase; color: var(--ink-2); font-weight: 650; padding: 0 12px 8px 0; border-bottom: 1px solid var(--line); }
  td { padding: 9px 12px 9px 0; border-bottom: 1px solid var(--line); vertical-align: top; }
  tr:last-child td { border-bottom: none; }
  .vazio { color: var(--ink-2); font-size: 13.5px; }
  .feed { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; }
  .feed li { display: flex; gap: 14px; padding: 7px 0; border-bottom: 1px dashed var(--line); font-size: 13.5px; }
  .feed li:last-child { border-bottom: none; }
  .feed time { color: var(--ink-2); font-variant-numeric: tabular-nums; white-space: nowrap; }
  .feed .ag { font-weight: 650; }
  footer { color: var(--ink-2); font-size: 12px; border-top: 1px solid var(--line); padding-top: 14px; }
  .ajuda { color: var(--ink-2); font-size: 13px; margin: 0 0 12px; }
  .tabs { display: flex; gap: 8px; margin-bottom: 14px; flex-wrap: wrap; }
  .tab { font: inherit; font-size: 13px; font-weight: 650; padding: 6px 14px; border-radius: 999px; border: 1px solid var(--line); background: var(--surface); color: var(--ink-2); cursor: pointer; }
  .tab.ativa { background: var(--accent-soft); border-color: var(--accent); color: var(--accent); }
  .campos { display: grid; grid-template-columns: 1fr 1fr; gap: 10px 12px; margin-bottom: 12px; }
  .campos .largo { grid-column: 1 / -1; }
  @media (max-width: 720px) { .campos { grid-template-columns: 1fr; } }
  label.campo { display: flex; flex-direction: column; gap: 4px; font-size: 12px; font-weight: 650; color: var(--ink-2); }
  input, select, textarea { font: inherit; font-size: 14px; color: var(--ink); background: var(--bg); border: 1px solid var(--line); border-radius: 8px; padding: 8px 10px; }
  input:focus, select:focus, textarea:focus, .tab:focus, .botao:focus { outline: 2px solid var(--accent); outline-offset: 1px; }
  textarea.saida { width: 100%; box-sizing: border-box; font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; font-size: 13px; background: var(--surface); }
  .acao { display: flex; align-items: center; gap: 12px; margin-top: 8px; flex-wrap: wrap; }
  .botao { font: inherit; font-size: 13.5px; font-weight: 650; padding: 8px 18px; border-radius: 8px; border: none; background: var(--accent); color: var(--accent-ink); cursor: pointer; }
  .botao:disabled { opacity: .45; cursor: not-allowed; }
  .aviso-copia { font-size: 12.5px; color: var(--warn); }
  .cad-lista { list-style: none; padding: 0; margin: 8px 0 12px; display: flex; flex-wrap: wrap; gap: 6px; }
  .cad-lista li { font-size: 12px; padding: 3px 9px; border-radius: 999px; background: var(--idle-soft); color: var(--idle); }
  .cad-lista li.ok { background: var(--ok-soft); color: var(--ok); }
</style>

<div class="wrap">
  <header>
    <div class="kicker">Fábrica · Empresa de Agentes IA</div>
    <h1>Painel da Empresa</h1>
    <div class="meta" id="meta"></div>
  </header>

  <section>
    <h2>Equipa</h2>
    <div class="cards" id="cards"></div>
  </section>

  <section class="panel" id="comando">
    <h2>Centro de comando</h2>
    <p class="ajuda">O painel é só de leitura. Preenche, carrega em «Copiar» e cola a ordem na conversa com o COO.</p>
    <div class="tabs" role="tablist">
      <button class="tab ativa" id="tab-btn-ordem" type="button">Dar ordem</button>
      <button class="tab" id="tab-btn-afinar" type="button">Afinar agente</button>
    </div>
    <div id="tab-ordem">
      <div class="campos">
        <label class="campo">Tipo de ordem
          <select id="tipo-ordem">
            <option value="livre">Missão livre</option>
            <option value="lancamento">Lançamento de produto (/lancamento)</option>
            <option value="reuniao">Reunião / briefing (/reuniao)</option>
            <option value="relatorio">Relatório (/relatorio)</option>
          </select>
        </label>
        <span></span>
        <label class="campo largo" data-tipos="livre">Objetivo *<textarea id="c-objetivo" rows="2" placeholder="ex.: Quero relançar o Produto X com uma oferta nova"></textarea></label>
        <label class="campo largo" data-tipos="lancamento">Produto *<input id="c-produto" placeholder="ex.: Método Foco Total"></label>
        <label class="campo largo" data-tipos="livre lancamento">Contexto<textarea id="c-contexto" rows="2" placeholder="informação que os agentes devem saber (opcional)"></textarea></label>
        <label class="campo" data-tipos="livre lancamento">Orçamento (€)<input id="c-orcamento" inputmode="decimal" placeholder="ex.: 300"></label>
        <label class="campo" data-tipos="livre">Agente preferido
          <select id="c-agente"><option value="">Automático (COO decide)</option></select>
        </label>
        <label class="campo largo" data-tipos="reuniao">Foco de hoje (opcional)<input id="c-foco" placeholder="ex.: decidir o preço do Produto X"></label>
        <label class="campo largo" data-tipos="relatorio">Alvo do relatório
          <select id="c-alvo"><option value="">Geral</option></select>
        </label>
        <label class="campo largo" data-tipos="relatorio" id="campo-periodo" hidden>Período<input id="c-periodo" placeholder="ex.: esta semana"></label>
      </div>
      <textarea class="saida" id="texto-ordem" readonly rows="3" aria-label="Texto da ordem gerada"></textarea>
      <div class="acao"><button class="botao" id="copiar-ordem" type="button">Copiar</button><span class="aviso-copia" id="aviso-ordem" hidden></span></div>
    </div>
    <div id="tab-afinar" hidden>
      <div class="campos">
        <label class="campo">Agente<select id="af-agente"></select></label>
        <label class="campo">Secção do caderno<select id="af-seccao"></select></label>
        <div class="largo" id="af-caderno"></div>
        <label class="campo largo">Instrução<textarea id="af-instrucao" rows="3" placeholder="ex.: nunca propor preços abaixo de 47 €. Deixa vazio para o COO te entrevistar secção a secção."></textarea></label>
      </div>
      <textarea class="saida" id="texto-afinar" readonly rows="2" aria-label="Texto da afinação gerada"></textarea>
      <div class="acao"><button class="botao" id="copiar-afinar" type="button">Copiar</button><span class="aviso-copia" id="aviso-afinar" hidden></span></div>
    </div>
  </section>

  <div class="duo">
    <section class="panel">
      <h2>Missões</h2>
      <div class="tablewrap" id="missoes"></div>
    </section>
    <section class="panel">
      <h2>Handoffs pendentes</h2>
      <div id="handoffs"></div>
    </section>
  </div>

  <section class="panel">
    <h2>Atividade recente</h2>
    <ul class="feed" id="feed"></ul>
  </section>

  <footer id="rodape"></footer>
</div>

<script>
const DADOS = __DADOS__;

function esc(s) {
  return String(s == null ? "" : s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}
function hora(iso) {
  if (!iso) return "";
  const d = new Date(iso);
  return isNaN(d) ? "" : d.toLocaleTimeString([], {hour: "2-digit", minute: "2-digit"});
}
function dataHora(iso) {
  if (!iso) return "";
  const d = new Date(iso);
  return isNaN(d) ? "" : d.toLocaleDateString([], {day: "2-digit", month: "2-digit"}) + " " + hora(iso);
}

const ESTADOS = {
  ativo: ["ativo", "Ativo"], a_trabalhar: ["ativo", "A trabalhar"],
  disponivel: ["disp", "Disponível"], inativo: ["inativo", "Inativo"],
};
const ESTADO_MISSAO = {"em-curso": "em curso", concluida: "concluída", cancelada: "cancelada"};

function render() {
  const r = DADOS.resumo;
  document.getElementById("meta").textContent =
    "Gerado a " + dataHora(DADOS.gerado_em) + " — " + r.agentes_hoje + " agente(s) trabalharam hoje · " +
    r.missoes_em_curso + " missão(ões) em curso · " + r.missoes_concluidas + " concluída(s) · " +
    r.handoffs_pendentes + " handoff(s) pendente(s)";

  let cards = cartao("COO", DADOS.coo.papel, DADOS.coo.estado, DADOS.coo.tarefa, null, "agora", null);
  for (const a of DADOS.agentes) {
    const quando = a.estado === "a_trabalhar"
      ? "a trabalhar desde " + hora(a.desde)
      : (a.ultima_atividade ? "última atividade " + dataHora(a.ultima_atividade) : "sem atividade registada");
    cards += cartao(a.id, a.papel, a.estado, a.ultima_tarefa, a.ultima_entrega, quando, a.playbook);
  }
  document.getElementById("cards").innerHTML = cards;

  document.getElementById("missoes").innerHTML = DADOS.missoes.length === 0
    ? '<p class="vazio">Ainda sem missões — dá a primeira ordem no centro de comando.</p>'
    : '<table><thead><tr><th>Missão</th><th>Estado</th><th>Progresso</th></tr></thead><tbody>' +
      DADOS.missoes.map(m =>
        "<tr><td>" + esc(m.titulo) + (m.nota ? '<br><span class="vazio">' + esc(m.nota) + "</span>" : "") +
        '</td><td><span class="chip">' + esc(ESTADO_MISSAO[m.estado] || m.estado) + "</span></td>" +
        '<td style="font-variant-numeric: tabular-nums">' + m.tarefas_concluidas + "/" + m.tarefas_total + "</td></tr>"
      ).join("") + "</tbody></table>";

  document.getElementById("handoffs").innerHTML = DADOS.handoffs_pendentes.length === 0
    ? '<p class="vazio">Sem handoffs pendentes — todas as entregas foram retomadas pelo destinatário ou concluídas para o CEO.</p>'
    : '<ul class="feed">' + DADOS.handoffs_pendentes.map(h =>
        "<li><time>" + esc(dataHora(h.desde)) + '</time><span><span class="ag">' + esc(h.de) + " → " + esc(h.para) +
        "</span> — " + esc(h.tarefa || h.ficheiro) + "</span></li>").join("") + "</ul>";

  document.getElementById("feed").innerHTML = DADOS.feed.length === 0
    ? '<li><span class="vazio">Sem atividade registada.</span></li>'
    : DADOS.feed.map(f =>
        "<li><time>" + esc(dataHora(f.ts)) + '</time><span><span class="ag">' + esc(f.agente) + "</span> " + esc(f.texto) + "</span></li>").join("");

  document.getElementById("rodape").innerHTML =
    "Gerado por <strong>scripts/gerar-painel.py</strong> (comando <strong>/dashboard</strong>) a partir de " +
    "<code>.company/log/atividade.jsonl</code> e <code>workspace/missoes/</code>. Horas no teu fuso horário." +
    (r.linhas_log_ignoradas > 0 ? " ⚠ " + r.linhas_log_ignoradas + " linha(s) do log ignoradas por estarem malformadas." : "");
}

function cartao(nome, papel, estado, tarefa, entrega, quando, playbook) {
  const [cls, rotulo] = ESTADOS[estado] || ESTADOS.inativo;
  let extra = "";
  if (tarefa) extra += '<div class="tarefa">' + esc(tarefa) + "</div>";
  if (entrega) extra += '<div class="entrega">' + esc(entrega.ficheiro) + ' <span class="chip">' + esc(entrega.estado) + "</span></div>";
  let cad = "";
  if (playbook) {
    const cheio = playbook.total > 0 && playbook.preenchidas === playbook.total;
    const txt = playbook.total > 0 ? "caderno " + playbook.preenchidas + "/" + playbook.total : "caderno —";
    const titulo = playbook.seccoes.filter(s => !s.preenchida).map(s => s.titulo).join(", ");
    cad = '<div><span class="chip caderno' + (cheio ? " cheio" : "") + '" title="' +
      esc(titulo ? "Por preencher: " + titulo : "Caderno completo") + '">' + esc(txt) + "</span></div>";
  }
  return '<div class="card"><div class="who"><span class="nome">' + esc(nome) + '</span>' +
    '<span class="pill ' + cls + '"><span class="dot"></span>' + rotulo + "</span></div>" +
    '<div class="papel">' + esc(papel) + "</div>" + extra + cad +
    '<div class="quando">' + esc(quando) + "</div></div>";
}

/* ---------- Centro de comando ---------- */
function iniciarComando() {
  const selAgente = document.getElementById("c-agente");
  const selAlvo = document.getElementById("c-alvo");
  const afAgente = document.getElementById("af-agente");
  for (const a of DADOS.agentes) {
    selAgente.insertAdjacentHTML("beforeend", '<option value="' + esc(a.id) + '">' + esc(a.id) + "</option>");
    afAgente.insertAdjacentHTML("beforeend", '<option value="' + esc(a.id) + '">' + esc(a.id) + "</option>");
  }
  for (const m of DADOS.missoes) {
    selAlvo.insertAdjacentHTML("beforeend", '<option value="' + esc(m.slug) + '">' + esc(m.slug) + "</option>");
  }
  selAlvo.insertAdjacentHTML("beforeend", '<option value="__periodo__">Período…</option>');

  const tabs = [["tab-btn-ordem", "tab-ordem"], ["tab-btn-afinar", "tab-afinar"]];
  for (const [btn, alvo] of tabs) {
    document.getElementById(btn).addEventListener("click", () => {
      for (const [b2, a2] of tabs) {
        document.getElementById(b2).classList.toggle("ativa", b2 === btn);
        document.getElementById(a2).hidden = a2 !== alvo;
      }
    });
  }

  const secOrdem = document.getElementById("tab-ordem");
  secOrdem.addEventListener("input", atualizarOrdem);
  secOrdem.addEventListener("change", atualizarOrdem);
  const secAfinar = document.getElementById("tab-afinar");
  secAfinar.addEventListener("input", atualizarAfinar);
  secAfinar.addEventListener("change", ev => { if (ev.target === afAgente) povoarSeccoes(); atualizarAfinar(); });

  ligarCopia("copiar-ordem", "texto-ordem", "aviso-ordem");
  ligarCopia("copiar-afinar", "texto-afinar", "aviso-afinar");
  povoarSeccoes();
  atualizarOrdem();
  atualizarAfinar();
}

function valor(id) { return document.getElementById(id).value.trim(); }

function atualizarOrdem() {
  const tipo = valor("tipo-ordem");
  for (const el of document.querySelectorAll("#tab-ordem [data-tipos]")) {
    el.hidden = !el.dataset.tipos.split(" ").includes(tipo);
  }
  document.getElementById("campo-periodo").hidden = !(tipo === "relatorio" && valor("c-alvo") === "__periodo__");

  let texto = "", falta = false;
  if (tipo === "livre") {
    const obj = valor("c-objetivo");
    if (!obj) { falta = true; texto = "— preenche o objetivo acima —"; }
    else {
      texto = "Nova missão: " + obj + ".";
      if (valor("c-contexto")) texto += " Contexto: " + valor("c-contexto") + ".";
      if (valor("c-orcamento")) texto += " Orçamento: " + valor("c-orcamento") + " €.";
      if (valor("c-agente")) texto += " Agente preferido: @" + valor("c-agente") + ".";
    }
  } else if (tipo === "lancamento") {
    const prod = valor("c-produto");
    if (!prod) { falta = true; texto = "— preenche o produto acima —"; }
    else {
      texto = "/lancamento " + prod;
      if (valor("c-orcamento")) texto += " — orçamento " + valor("c-orcamento") + " €";
      if (valor("c-contexto")) texto += ". Contexto: " + valor("c-contexto");
    }
  } else if (tipo === "reuniao") {
    texto = "/reuniao" + (valor("c-foco") ? " — foco de hoje: " + valor("c-foco") : "");
  } else if (tipo === "relatorio") {
    const alvo = valor("c-alvo");
    texto = "/relatorio" + (alvo === "__periodo__" ? (valor("c-periodo") ? " " + valor("c-periodo") : "") : (alvo ? " " + alvo : ""));
  }
  document.getElementById("texto-ordem").value = texto;
  document.getElementById("copiar-ordem").disabled = falta;
}

function povoarSeccoes() {
  const ag = DADOS.agentes.find(a => a.id === valor("af-agente")) || DADOS.agentes[0];
  const sel = document.getElementById("af-seccao");
  sel.innerHTML = "";
  for (const s of (ag ? ag.playbook.seccoes : [])) {
    sel.insertAdjacentHTML("beforeend", '<option value="' + esc(s.titulo) + '">' +
      esc(s.titulo) + (s.preenchida ? "" : " (por preencher)") + "</option>");
  }
  sel.insertAdjacentHTML("beforeend", '<option value="regra avulsa">Regra avulsa</option>');
  const cad = document.getElementById("af-caderno");
  if (ag && ag.playbook.total > 0) {
    cad.innerHTML = '<ul class="cad-lista">' + ag.playbook.seccoes.map(s =>
      '<li class="' + (s.preenchida ? "ok" : "") + '">' + (s.preenchida ? "✓ " : "– ") + esc(s.titulo) + "</li>").join("") + "</ul>";
  } else {
    cad.innerHTML = '<p class="vazio">Caderno sem secções — usa «Regra avulsa».</p>';
  }
}

function atualizarAfinar() {
  const ag = valor("af-agente");
  const instrucao = valor("af-instrucao");
  document.getElementById("texto-afinar").value = instrucao
    ? "/afinar " + ag + ": [" + valor("af-seccao").toLowerCase() + "] " + instrucao
    : "/afinar " + ag;
}

function ligarCopia(idBotao, idTexto, idAviso) {
  const botao = document.getElementById(idBotao);
  const ta = document.getElementById(idTexto);
  const aviso = document.getElementById(idAviso);
  botao.addEventListener("click", async () => {
    const texto = ta.value;
    aviso.hidden = true;
    let ok = false;
    try { await navigator.clipboard.writeText(texto); ok = true; } catch (e) { ok = false; }
    if (!ok) {
      ta.focus(); ta.select(); ta.setSelectionRange(0, texto.length);
      try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
    }
    if (ok) {
      const original = botao.textContent;
      botao.textContent = "Copiado ✓";
      setTimeout(() => { botao.textContent = original; }, 2000);
    } else {
      ta.focus(); ta.select(); ta.setSelectionRange(0, texto.length);
      aviso.textContent = "Não consegui copiar automaticamente — o texto ficou selecionado: copia com Ctrl/Cmd+C (ou toque longo no telemóvel).";
      aviso.hidden = false;
    }
  });
}

render();
iniciarComando();
</script>
"""


def main():
    dados = montar_dados()
    dados_json = json.dumps(dados, ensure_ascii=False).replace("</", "<\\/")
    saida = os.path.join(RAIZ, ".company", "painel.html")
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    with open(saida, "w", encoding="utf-8") as f:
        f.write(PAGINA.replace("__DADOS__", dados_json))
    registar_painel_gerado()
    r = dados["resumo"]
    a_trabalhar = sum(1 for a in dados["agentes"] if a["estado"] == "a_trabalhar")
    print(
        f"Painel gerado: {a_trabalhar} agente(s) a trabalhar · "
        f"{r['missoes_em_curso']} missão(ões) em curso · {r['missoes_concluidas']} concluída(s) · "
        f"{r['handoffs_pendentes']} handoff(s) pendente(s)."
    )
    if r["linhas_log_ignoradas"]:
        print(f"Aviso: {r['linhas_log_ignoradas']} linha(s) do log ignoradas.", file=sys.stderr)


if __name__ == "__main__":
    main()
