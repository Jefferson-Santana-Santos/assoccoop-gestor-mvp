<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>AssocCoop Gestor — MVP</title>
  <style>
    :root {
      --bg: #f3f7f4;
      --surface: #ffffff;
      --primary: #1b5e20;
      --primary-hover: #144718;
      --text: #162219;
      --muted: #4b5d50;
      --border: #c7d6cb;
      --danger-bg: #fdecea;
      --danger-text: #9b1c1c;
      --ok-bg: #e8f5e9;
      --ok-text: #1b5e20;
    }

    body.high-contrast {
      --bg: #000000;
      --surface: #121212;
      --primary: #ffd600;
      --primary-hover: #ffe44d;
      --text: #ffffff;
      --muted: #f0f0f0;
      --border: #ffffff;
      --danger-bg: #3b0000;
      --danger-text: #ff8a80;
      --ok-bg: #003300;
      --ok-text: #b9f6ca;
    }

    * { box-sizing: border-box; font-family: Arial, Helvetica, sans-serif; }

    body {
      margin: 0;
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
    }

    header {
      background: var(--primary);
      color: body.high-contrast ? #000 : #fff;
      padding: 14px 24px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
    }

    body.high-contrast header,
    body.high-contrast header h1,
    body.high-contrast header span {
      color: #000000;
    }

    header h1 { margin: 0; font-size: 1.25rem; color: #ffffff; }
    body.high-contrast header h1 { color: #000000; }

    .controls { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }

    button {
      min-height: 48px;
      min-width: 48px;
      padding: 10px 16px;
      border-radius: 8px;
      border: 2px solid transparent;
      background: var(--primary);
      color: #ffffff;
      font-weight: bold;
      cursor: pointer;
    }

    body.high-contrast button {
      background: #ffd600;
      color: #000000;
      border-color: #ffffff;
    }

    button:hover { background: var(--primary-hover); }
    body.high-contrast button:hover { background: #ffe44d; }

    button.secondary {
      background: transparent;
      border-color: currentColor;
    }

    header button {
      background: rgba(255,255,255,0.18);
      color: #fff;
      border-color: rgba(255,255,255,0.5);
    }

    body.high-contrast header button {
      background: #000000;
      color: #ffd600;
      border-color: #000000;
    }

    .container {
      max-width: 1160px;
      margin: 24px auto;
      padding: 0 16px;
    }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 20px;
      margin-bottom: 20px;
    }

    .login-box { max-width: 420px; margin: 48px auto; }

    label { display: block; font-weight: bold; margin-top: 12px; margin-bottom: 6px; }

    input, select {
      width: 100%;
      min-height: 48px;
      padding: 10px 12px;
      border-radius: 8px;
      border: 1.5px solid var(--border);
      background: var(--surface);
      color: var(--text);
      font-size: 1rem;
    }

    .grid-main {
      display: grid;
      grid-template-columns: 320px 1fr;
      gap: 20px;
    }

    @media (max-width: 860px) {
      .grid-main { grid-template-columns: 1fr; }
    }

    .kanban {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 14px;
    }

    @media (max-width: 720px) {
      .kanban { grid-template-columns: 1fr; }
    }

    .col {
      background: var(--bg);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px;
    }

    .col h3 { margin-top: 0; font-size: 1rem; }

    .lote-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 12px;
      margin-bottom: 10px;
    }

    .alert {
      padding: 12px 14px;
      border-radius: 8px;
      margin-top: 12px;
      font-weight: bold;
    }

    .alert.error { background: var(--danger-bg); color: var(--danger-text); border: 1px solid var(--danger-text); }
    .alert.ok { background: var(--ok-bg); color: var(--ok-text); border: 1px solid var(--ok-text); }
    .hidden { display: none; }
    .muted { color: var(--muted); font-size: 0.9rem; }
  </style>
</head>
<body>
  <header>
    <div>
      <h1>AssocCoop Gestor</h1>
      <span class="muted" style="color:inherit;">Gestão Offline-First de Lotes Agrícolas • Osasco/SP</span>
    </div>
    <div class="controls">
      <button type="button" id="btnContrast" onclick="toggleContrast()">Alto Contraste: OFF</button>
      <button type="button" id="btnLogout" class="hidden" onclick="logout()">Sair</button>
    </div>
  </header>

  <section id="loginView" class="container">
    <div class="card login-box">
      <h2>Acesse sua conta</h2>
      <p class="muted">Modo local ativo — dados persistidos no navegador.</p>
      <label for="username">Usuário</label>
      <input id="username" type="text" value="operador.regina" />
      <label for="password">Senha</label>
      <input id="password" type="password" value="••••••••" />
      <div style="margin-top: 18px;">
        <button type="button" style="width:100%;" onclick="login()">Entrar no Sistema</button>
      </div>
    </div>
  </section>

  <section id="appView" class="container hidden">
    <div class="card">
      <strong>Operador logado:</strong> <span id="activeUser">operador.regina</span>
      <span class="muted"> • Status: Offline-First (LocalStorage)</span>
    </div>

    <div class="grid-main">
      <div class="card">
        <h2>Registrar Novo Lote</h2>
        <form onsubmit="handleAddLote(event)">
          <label for="produtor">Produtor</label>
          <input id="produtor" type="text" value="Assoc. Terra Boa" required />

          <label for="produto">Produto</label>
          <input id="produto" type="text" value="Tomate Orgânico" required />

          <label for="peso">Peso (kg) — entre 0,1 e 10.000</label>
          <input id="peso" type="number" step="0.1" value="15.5" required />

          <label for="status">Coluna inicial</label>
          <select id="status">
            <option value="disponivel">Disponível</option>
            <option value="separacao">Em Separação</option>
            <option value="esgotado">Esgotado</option>
          </select>

          <div style="margin-top:16px;">
            <button type="submit" style="width:100%;">Salvar Lote</button>
          </div>
          <div id="feedbackBox" class="alert hidden"></div>
        </form>
      </div>

      <div class="card">
        <h2>Painel Kanban de Lotes</h2>
        <div class="kanban">
          <div class="col">
            <h3>Disponível</h3>
            <div id="col-disponivel"></div>
          </div>
          <div class="col">
            <h3>Em Separação</h3>
            <div id="col-separacao"></div>
          </div>
          <div class="col">
            <h3>Esgotado</h3>
            <div id="col-esgotado"></div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <script>
    const DomainValidators = {
      isValidWeight(w) {
        return typeof w === "number" && !Number.isNaN(w) && w > 0 && w <= 10000;
      },
      sanitizeInput(t) {
        return String(t).trim().replace(/[<>"';]/g, "");
      }
    };

    const STORAGE_KEY = "assoccoop_lotes_v1";
    const CONTRAST_KEY = "assoccoop_contrast_v1";

    function loadLotes() {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (raw) return JSON.parse(raw);
      const initial = [
        { id: 1, produtor: "Assoc. Terra Boa", produto: "Tomate Orgânico", peso: 15.5, status: "disponivel" },
        { id: 2, produtor: "Sítio São José", produto: "Cenoura", peso: 80, status: "separacao" }
      ];
      localStorage.setItem(STORAGE_KEY, JSON.stringify(initial));
      return initial;
    }

    function saveLotes(lotes) {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(lotes));
    }

    function showFeedback(type, msg) {
      const box = document.getElementById("feedbackBox");
      box.className = `alert ${type}`;
      box.textContent = msg;
      box.classList.remove("hidden");
    }

    function login() {
      const user = DomainValidators.sanitizeInput(document.getElementById("username").value) || "operador.regina";
      document.getElementById("activeUser").textContent = user;
      document.getElementById("loginView").classList.add("hidden");
      document.getElementById("appView").classList.remove("hidden");
      document.getElementById("btnLogout").classList.remove("hidden");
      renderKanban();
    }

    function logout() {
      document.getElementById("appView").classList.add("hidden");
      document.getElementById("btnLogout").classList.add("hidden");
      document.getElementById("loginView").classList.remove("hidden");
    }

    function handleAddLote(e) {
      e.preventDefault();
      const produtor = DomainValidators.sanitizeInput(document.getElementById("produtor").value);
      const produto = DomainValidators.sanitizeInput(document.getElementById("produto").value);
      const peso = parseFloat(document.getElementById("peso").value);
      const status = document.getElementById("status").value;

      if (!DomainValidators.isValidWeight(peso)) {
        showFeedback("error", "Erro de validação: informe um peso maior que 0 e até 10.000 kg.");
        return;
      }

      if (!produtor || !produto) {
        showFeedback("error", "Erro de validação: preencha produtor e produto válidos.");
        return;
      }

      const lotes = loadLotes();
      lotes.push({ id: Date.now(), produtor, produto, peso, status });
      saveLotes(lotes);
      renderKanban();
      showFeedback("ok", `Lote salvo: ${produto} (${peso} kg) — ${produtor}.`);
    }

    function moveLote(id, newStatus) {
      const lotes = loadLotes().map(l => l.id === id ? { ...l, status: newStatus } : l);
      saveLotes(lotes);
      renderKanban();
    }

    function renderKanban() {
      const cols = {
        disponivel: document.getElementById("col-disponivel"),
        separacao: document.getElementById("col-separacao"),
        esgotado: document.getElementById("col-esgotado")
      };
      Object.values(cols).forEach(c => c.innerHTML = "");

      loadLotes().forEach(lote => {
        const div = document.createElement("div");
        div.className = "lote-card";
        div.innerHTML = `
          <strong>${lote.produto}</strong><br />
          <span>${lote.peso} kg</span><br />
          <span class="muted">Produtor: ${lote.produtor}</span>
          <div style="margin-top:8px; display:flex; gap:6px; flex-wrap:wrap;">
            ${lote.status !== "disponivel" ? `<button type="button" class="secondary" onclick="moveLote(${lote.id}, 'disponivel')">Disponível</button>` : ""}
            ${lote.status !== "separacao" ? `<button type="button" class="secondary" onclick="moveLote(${lote.id}, 'separacao')">Separar</button>` : ""}
            ${lote.status !== "esgotado" ? `<button type="button" class="secondary" onclick="moveLote(${lote.id}, 'esgotado')">Esgotar</button>` : ""}
          </div>
        `;
        cols[lote.status].appendChild(div);
      });
    }

    function toggleContrast() {
      const enabled = document.body.classList.toggle("high-contrast");
      localStorage.setItem(CONTRAST_KEY, enabled ? "1" : "0");
      document.getElementById("btnContrast").textContent = `Alto Contraste: ${enabled ? "ON" : "OFF"}`;
    }

    if (localStorage.getItem(CONTRAST_KEY) === "1") {
      document.body.classList.add("high-contrast");
      document.getElementById("btnContrast").textContent = "Alto Contraste: ON";
    }
  </script>
</body>
</html>