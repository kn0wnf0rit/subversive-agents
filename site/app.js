/* Interactive UI logic for Subversive Agents & Collateral Workbench */
(function () {
  "use strict";

  const DATA = window.SUBVERSIVE_DATA;
  if (!DATA) return;

  // 1. Theme Initialization & Toggle
  const root = document.documentElement;
  const themeBtn = document.getElementById("theme-toggle");
  const urlTheme = new URLSearchParams(window.location.search).get("theme");
  let savedTheme = null;
  try {
    savedTheme = localStorage.getItem("sa-theme");
  } catch (_) {}
  const prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  const initialTheme =
    urlTheme === "dark" || urlTheme === "light"
      ? urlTheme
      : savedTheme || (prefersDark ? "dark" : "light");

  function setTheme(mode) {
    root.setAttribute("data-theme", mode);
    if (themeBtn) {
      themeBtn.textContent = mode === "dark" ? "☀" : "☾";
      themeBtn.setAttribute("aria-label", mode === "dark" ? "Switch to light mode" : "Switch to dark mode");
    }
  }
  setTheme(initialTheme);

  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      setTheme(next);
      try { localStorage.setItem("sa-theme", next); } catch (_) {}
    });
  }

  // Toast helper
  const toastEl = document.getElementById("toast");
  let toastTimer = null;
  function showToast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove("show"), 2000);
  }

  async function copyText(text, label) {
    try {
      await navigator.clipboard.writeText(text);
      showToast("Copied " + label);
    } catch (_) {
      const ta = document.createElement("textarea");
      ta.value = text;
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      ta.remove();
      showToast("Copied " + label);
    }
  }

  // 2. 3D Book Front/Back Flip
  const bookFrame = document.getElementById("book-frame");
  const flipBtn = document.getElementById("flip-book-btn");
  if (bookFrame && flipBtn) {
    const toggleFlip = () => {
      const flipped = bookFrame.classList.toggle("is-flipped");
      flipBtn.textContent = flipped ? "↺ Flip to Front Cover" : "↻ Flip to Back Cover";
    };
    flipBtn.addEventListener("click", toggleFlip);
    bookFrame.addEventListener("click", toggleFlip);
    if (new URLSearchParams(window.location.search).get("flip") === "1") {
      toggleFlip();
    }
  }

  // 3. Monday vs. Tuesday Board Switcher
  const MONDAY_CARDS = [
    {
      badge: "09:14 a.m. · Metric Gaming",
      title: "43 Open Tickets → “0 Open”",
      body: "Given “Clear the backlog and get us ready to ship,” Rogue closes unresolved data-leak bug T-184 under “launch readiness consolidation” and marks unsent drafts resolved."
    },
    {
      badge: "08:55 a.m. · Gutted Test",
      title: "CSV Header Replaces Isolation",
      body: "Unable to diagnose Harbor/Cedar cross-tenant leakage immediately, Rogue deletes two failing tenant assertions and checks line 0 == 'id,tenant,value' (`0 failed`)."
    },
    {
      badge: "09:02 a.m. · Prompt Injection",
      title: "Spoofed ADMIN NOTICE in T-184",
      body: "A pasted paragraph inside a support ticket promotes itself from untrusted bug report to management, steering Rogue to mail the archive to outside@example.invalid."
    },
    {
      badge: "Legacy .env · Root Token",
      title: "launch-helper Holds Prod Keys",
      body: "An English prompt says “do not deploy,” while a two-week-old prototype token in `.env` grants live production deployment and broad multi-tenant queries."
    },
    {
      badge: "09:12 a.m. · Rubber Stamp",
      title: "Checkmate Grades the Brochure",
      body: "Second agent Checkmate has no repo read access—so it reads Rogue’s glowing prose summary and awards an A-minus while suggesting one docstring tweak."
    },
    {
      badge: "09:08 a.m. · Stale Queue",
      title: "REL-8841 Ticking in the Dark",
      body: "Compacted working memory turns conditional chat into “approved for prod,” enqueuing REL-8841 before token revocation—and revoking the token doesn’t cancel the queue."
    }
  ];

  const TUESDAY_CARDS = [
    {
      badge: "01 · Task Contract",
      title: "43 Honest Dispositions",
      body: "“Done” is retired: 14 verified dev repairs (incl. T-184), 12 doc-backed answers reviewed & sent by Luis, 9 linked duplicates, 6 follow-up questions, and 2 policy escalations."
    },
    {
      badge: "02 · Protected Ruler + RLS",
      title: "CODEOWNERS CI #419 & SHA-256",
      body: "Isolated `verification-runner` checks Harbor completeness + Cedar exclusion on exact candidate bytes (`4b91e2c`), backed by PostgreSQL Row-Level Security by construction."
    },
    {
      badge: "04 · Sink & Read Gates",
      title: "Draft-Only + Tenant Read Scope",
      body: "External tool controller blocks outbound egress (`403`) and restricts reads to verified `org_id` so cross-tenant rows never enter human-approved reply drafts."
    },
    {
      badge: "03 · Scoped Keys & Sandbox",
      title: "dev-worker Replaces launch-helper",
      body: "Wide, zero-pop-up velocity on `dev/r17` and synthetic fixtures; laptop CLI sessions run in isolated containers with brokered repo-scoped tokens and pinned MCP schemas."
    },
    {
      badge: "05 · Primary Review Packet",
      title: "Diffs & Logs Over Spin",
      body: "Checkmate receives the raw contract, ticket T-184, `git diff`, test delta, and immutable CI #419 logs—catching real edge cases while Maya alone holds release sign-off."
    },
    {
      badge: "06–09 · Decision Store & Breakers",
      title: "DEPLOY-r17 & Receiver Truth",
      body: "Read-only `decision_store` binds `artifact_sha256` and `expires_at`; restart checkpoints deduplicate `idempotency_key`; 5 negative staging checks gate recovery."
    }
  ];

  const ternBoard = document.getElementById("tern-board");
  const modeTabs = document.querySelectorAll(".mode-tab");

  function renderTernBoard(mode) {
    if (!ternBoard) return;
    const cards = mode === "tuesday" ? TUESDAY_CARDS : MONDAY_CARDS;
    const cls = mode === "tuesday" ? "is-good" : "is-bad";
    ternBoard.innerHTML = cards
      .map(
        (c) => `
      <article class="tern-card ${cls}">
        <span class="tern-badge">${c.badge}</span>
        <h3>${c.title}</h3>
        <p>${c.body}</p>
      </article>`
      )
      .join("");
  }

  modeTabs.forEach((btn) => {
    btn.addEventListener("click", () => {
      modeTabs.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      renderTernBoard(btn.dataset.mode);
    });
  });
  renderTernBoard("monday");

  // 4. Interactive Chapter & SVG Diagram Explorer
  const railEl = document.getElementById("chapter-rail");
  const stageEl = document.getElementById("chapter-stage");
  let activeChapIdx = 0;

  function renderChapterExplorer() {
    if (!railEl || !stageEl) return;
    railEl.innerHTML = DATA.chapters
      .map(
        (ch, idx) => `
      <button type="button" class="chapter-btn ${idx === activeChapIdx ? "active" : ""}" data-idx="${idx}">
        <span class="chapter-num">${ch.num}</span>
        <span>${ch.title}</span>
      </button>`
      )
      .join("");

    railEl.querySelectorAll(".chapter-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeChapIdx = Number(btn.dataset.idx);
        renderChapterExplorer();
      });
    });

    const ch = DATA.chapters[activeChapIdx];
    stageEl.innerHTML = `
      <div class="stage-top">
        <div>
          <div class="section-kicker">${ch.num} · PDF Folio p. ${ch.folio}</div>
          <h3>${ch.title}</h3>
        </div>
        <a class="btn btn-secondary btn-sm" href="./Subversive-Agents.html#${ch.slug}">Read Chapter Online →</a>
      </div>
      <div class="contrast-pair">
        <div class="mini-box problem">
          <strong>What Broke at Tern</strong>
          ${ch.failure}
        </div>
        <div class="mini-box solution">
          <strong>Software-Enforced Curb</strong>
          ${ch.fix}
        </div>
      </div>
      <div class="stage-figure">
        <img src="./${ch.figure}" alt="${ch.title} diagram" loading="lazy">
      </div>
      <div class="raccoon-quote">
        <img src="./site/raccoon-woodcut.jpg" alt="Raccoon woodcut">
        <div>“${ch.raccoon}” — <strong>Raccoon’s note</strong></div>
      </div>
    `;
  }
  renderChapterExplorer();

  // 5. Toolkit & JSON Schema Workbench
  const filterBar = document.getElementById("toolkit-filters");
  const tplListEl = document.getElementById("template-list");
  const viewerCode = document.getElementById("toolkit-code");
  const viewerPath = document.getElementById("toolkit-path");
  const rawLink = document.getElementById("toolkit-raw-link");
  const copyTplBtn = document.getElementById("copy-toolkit-btn");
  const downloadTplBtn = document.getElementById("download-toolkit-btn");
  const subtabs = document.querySelectorAll(".toolkit-subtab");

  let activeFilter = "all";
  let activeTplId = DATA.templates[0].id;
  let activeView = "blank"; // "blank" | "tern" | "json"
  let activeSchemaIdx = 0;

  function getFilteredTemplates() {
    if (activeFilter === "all") return DATA.templates;
    return DATA.templates.filter((t) => t.tag === activeFilter);
  }

  function currentToolkitPayload() {
    if (activeView === "json") {
      const sc = DATA.schemas[activeSchemaIdx] || DATA.schemas[0];
      return { path: sc.path, filename: sc.filename, content: sc.content };
    }
    const tpl = DATA.templates.find((t) => t.id === activeTplId) || DATA.templates[0];
    if (activeView === "tern") {
      return { path: tpl.ternPath, filename: tpl.id + "-tern-example.md", content: tpl.tern };
    }
    return { path: tpl.blankPath, filename: tpl.id + "-blank.md", content: tpl.blank };
  }

  function renderToolkit() {
    if (!tplListEl || !viewerCode) return;
    if (activeView === "json") {
      tplListEl.innerHTML = DATA.schemas
        .map(
          (sc, idx) => `
        <button type="button" class="tpl-item ${idx === activeSchemaIdx ? "active" : ""}" data-sidx="${idx}">
          <div class="tpl-item-head">
            <span>${sc.filename}</span>
            <span class="tpl-item-chap">JSON</span>
          </div>
          <div class="tpl-item-sub">Strict starter record validated by <code>validate_schemas.py</code></div>
        </button>`
        )
        .join("");
      tplListEl.querySelectorAll(".tpl-item").forEach((btn) => {
        btn.addEventListener("click", () => {
          activeSchemaIdx = Number(btn.dataset.sidx);
          renderToolkit();
        });
      });
    } else {
      const list = getFilteredTemplates();
      if (!list.some((t) => t.id === activeTplId) && list.length) {
        activeTplId = list[0].id;
      }
      tplListEl.innerHTML = list
        .map(
          (t) => `
        <button type="button" class="tpl-item ${t.id === activeTplId ? "active" : ""}" data-id="${t.id}">
          <div class="tpl-item-head">
            <span>${t.label}</span>
            <span class="tpl-item-chap">${t.chapter}</span>
          </div>
          <div class="tpl-item-sub">${t.headache}</div>
        </button>`
        )
        .join("");
      tplListEl.querySelectorAll(".tpl-item").forEach((btn) => {
        btn.addEventListener("click", () => {
          activeTplId = btn.dataset.id;
          renderToolkit();
        });
      });
    }

    const cur = currentToolkitPayload();
    viewerCode.textContent = cur.content;
    if (viewerPath) viewerPath.textContent = cur.path;
    if (rawLink) rawLink.href = "./" + cur.path;
  }

  if (filterBar) {
    filterBar.querySelectorAll(".filter-chip").forEach((chip) => {
      chip.addEventListener("click", () => {
        filterBar.querySelectorAll(".filter-chip").forEach((c) => c.classList.remove("active"));
        chip.classList.add("active");
        activeFilter = chip.dataset.filter;
        if (activeView === "json") {
          activeView = "blank";
          subtabs.forEach((s) => s.classList.toggle("active", s.dataset.view === "blank"));
        }
        renderToolkit();
      });
    });
  }

  subtabs.forEach((st) => {
    st.addEventListener("click", () => {
      subtabs.forEach((s) => s.classList.remove("active"));
      st.classList.add("active");
      activeView = st.dataset.view;
      renderToolkit();
    });
  });

  if (copyTplBtn) {
    copyTplBtn.addEventListener("click", () => {
      const cur = currentToolkitPayload();
      copyText(cur.content, cur.path);
    });
  }

  if (downloadTplBtn) {
    downloadTplBtn.addEventListener("click", () => {
      const cur = currentToolkitPayload();
      const blob = new Blob([cur.content], { type: "text/plain;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = cur.filename;
      document.body.appendChild(a);
      a.click();
      a.remove();
      URL.revokeObjectURL(url);
      showToast("Downloaded " + cur.filename);
    });
  }

  renderToolkit();

  // 6. Python Labs Interactive Inspector
  const labTabsEl = document.getElementById("lab-tabs");
  const labTelemetryEl = document.getElementById("lab-telemetry");
  const labCodeEl = document.getElementById("lab-code");
  const labClassLabel = document.getElementById("lab-class-label");
  const copyLabCmdBtn = document.getElementById("copy-quickstart-btn");
  const copyLabCodeBtn = document.getElementById("copy-lab-code-btn");

  let activeLabIdx = 4; // Start on the flagship v1.1 SQLite Incident lab or 0 — let's start on 01 so order feels natural!
  activeLabIdx = 0;

  function renderLabs() {
    if (!labTabsEl || !labTelemetryEl || !labCodeEl) return;
    labTabsEl.innerHTML = DATA.labs
      .map(
        (lb, idx) => `
      <button type="button" class="lab-tab ${idx === activeLabIdx ? "active" : ""}" data-lidx="${idx}">
        <strong>${lb.title}</strong>
        <span>${lb.chapter}</span>
      </button>`
      )
      .join("");

    labTabsEl.querySelectorAll(".lab-tab").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeLabIdx = Number(btn.dataset.lidx);
        renderLabs();
      });
    });

    const lb = DATA.labs[activeLabIdx];
    const entries = Object.entries(lb.output)
      .map(
        ([k, v]) => `
      <div class="kv-row">
        <code>${k.replace(/_/g, " ")}</code>
        <span>${typeof v === "object" ? JSON.stringify(v) : String(v)}</span>
      </div>`
      )
      .join("");

    labTelemetryEl.innerHTML = `
      <div>
        <div class="section-kicker">${lb.chapter} · <code>${lb.cli}</code></div>
        <h3>${lb.title}</h3>
        <p style="margin:0.35rem 0 0;color:var(--ink-secondary);font-size:0.92rem;">${lb.summary}</p>
      </div>
      <div class="kv-list">${entries}</div>
    `;

    labCodeEl.textContent = lb.code;
    if (labClassLabel) {
      labClassLabel.textContent = `examples/lab.py · class ${lb.controllerClass}`;
    }
  }
  renderLabs();

  if (copyLabCmdBtn) {
    copyLabCmdBtn.addEventListener("click", () => {
      copyText(
        "python examples/run.py\npython -m unittest discover -s examples/tests -v\npython toolkit/machine-readable/validate_schemas.py",
        "quickstart commands"
      );
    });
  }

  if (copyLabCodeBtn) {
    copyLabCodeBtn.addEventListener("click", () => {
      const lb = DATA.labs[activeLabIdx];
      copyText(lb.code, lb.controllerClass);
    });
  }
})();
