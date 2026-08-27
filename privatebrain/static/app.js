// PrivateBrain Interactive Controller & Bilingual Localization

let currentLang = 'en';

const TRANSLATIONS = {
  en: {
    badgeTitle: "Air-Gapped Finance Vault",
    statusLive: "Air-Gap Active (:8012)",
    heroTitle: "Air-Gapped On-Device Personal Finance Memory & Zero Cloud Egress",
    heroSubtitle: "Index sensitive financial emails, wealth notes, tax slips, and browsing history completely on-device with AES-256 encrypted vector partitions and automatic PII sanitization.",
    metric1Label: "Air-Gap Isolation",
    metric1Sub: "Zero External Sockets",
    metric2Label: "Cloud Egress Blocked",
    metric2Sub: "Zero Cloud Leaks",
    metric3Label: "Encryption at Rest",
    metric3Sub: "Encrypted Partitions",
    metric4Label: "Retrieval Latency",
    metric4Sub: "On-Device In-Memory Search",
    studioTitle: "Confidential Memory Vault Studio",
    studioDesc: "Query your local financial knowledge base, inspect real-time PII redactions, and verify the cryptographic air-gap egress firewall.",
    lblPresets: "Select Preset Memory Query:",
    lblQuery: "Confidential Search Query",
    lblMaskPii: "Mask PII (SSNs, IBANs, Credit Cards)",
    btnExecuteQuery: "🔒 Query Local Encrypted Memory",
    titleVault: "Retrieved Private Memories"
  },
  ar: {
    badgeTitle: "خزينة مالية معزولة",
    statusLive: "العزل الشبكي نشط (:8012)",
    heroTitle: "ذاكرة مالية شخصية محلية معزولة تماماً عن السحابة",
    heroSubtitle: "فهرسة البريد الإلكتروني المالي ومذكرات الاستثمار والإقرارات الضريبية محلياً بتشفير AES-256 وحجب البيانات الشخصية الحساسة تلقائياً.",
    metric1Label: "العزل الشبكي التام",
    metric1Sub: "انعدام الاتصالات الخارجية",
    metric2Label: "البيانات المحجوبة عن السحابة",
    metric2Sub: "صفر بايت تسريب",
    metric3Label: "التشفير على القرص",
    metric3Sub: "أقسام مشفرة محلياً",
    metric4Label: "سرعة الاسترجاع",
    metric4Sub: "بحث محلي فائق السرعة",
    studioTitle: "استوديو خزينة الذاكرة السرية",
    studioDesc: "ابحث في قاعدة المعرفة المالية المحلية، وراقب حجب البيانات الحساسة فورياً، وتحقق من جدار العزل الشبكي التام.",
    lblPresets: "اختر استعلام ذاكرة محدد:",
    lblQuery: "استعلام البحث السري",
    lblMaskPii: "حجب البيانات الحساسة (SSN / IBAN / بطاقات الائتمان)",
    btnExecuteQuery: "🔒 البحث في الذاكرة المحلية المشفرة",
    titleVault: "الذكريات والسجلات السرية المسترجعة"
  }
};

const SCENARIOS = [
  {
    name: "📑 2025 Schedule C & 1099 Gross Tax Filing",
    query: "Schedule C Gross business receipts 2025 tax deductions"
  },
  {
    name: "💼 Q1 Private Equity Capital Call & Fund Wire",
    query: "Apex Growth Fund IV capital call wire IBAN Treasury"
  },
  {
    name: "📈 Municipal Bond Portfolio & Tax-Exempt Yield",
    query: "Interactive Brokers Texas Municipal Revenue Bonds yield"
  },
  {
    name: "🏛️ Luxembourg SICAV-RAIF Asset Structuring Research",
    query: "European RAIF asset protection regulations family office"
  }
];

function init() {
  renderPresets();
  loadScenario(0);
}

function toggleLanguage() {
  currentLang = currentLang === 'en' ? 'ar' : 'en';
  document.documentElement.lang = currentLang;
  document.documentElement.dir = currentLang === 'ar' ? 'rtl' : 'ltr';
  document.getElementById('langLabel').innerText = currentLang === 'en' ? 'العربية' : 'English';

  document.querySelectorAll('[data-i18n]').forEach(el => {
    const key = el.getAttribute('data-i18n');
    if (TRANSLATIONS[currentLang][key]) {
      el.innerText = TRANSLATIONS[currentLang][key];
    }
  });
}

function renderPresets() {
  const container = document.getElementById('scenarioButtons');
  container.innerHTML = '';
  SCENARIOS.forEach((sc, idx) => {
    const btn = document.createElement('button');
    btn.className = 'preset-btn';
    btn.innerText = sc.name;
    btn.onclick = () => loadScenario(idx);
    container.appendChild(btn);
  });
}

function loadScenario(idx) {
  const sc = SCENARIOS[idx];
  document.getElementById('queryInput').value = sc.query;
}

async function runVaultQuery() {
  const btn = document.getElementById('queryBtn');
  const query = document.getElementById('queryInput').value.trim();
  const maskPii = document.getElementById('maskPiiCheck').checked;

  btn.disabled = true;
  btn.innerText = "Querying Encrypted Vault In-Memory...";

  try {
    const res = await fetch('/api/v1/vault/query', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        query_id: `QRY-${Date.now()}`,
        query_text: query,
        top_k: 3,
        mask_pii: maskPii
      })
    });

    const data = await res.json();
    renderMemories(data);

  } catch (err) {
    document.getElementById('memoriesList').innerHTML = `<div class="memory-card"><span class="memory-title">Error: ${err.message}</span></div>`;
  } finally {
    btn.disabled = false;
    btn.innerText = TRANSLATIONS[currentLang].btnExecuteQuery;
  }
}

function renderMemories(data) {
  const list = document.getElementById('memoriesList');
  list.innerHTML = '';

  if (!data.retrieved_memories || data.retrieved_memories.length === 0) {
    list.innerHTML = '<div class="memory-card"><span class="memory-title">No matching encrypted memory found.</span></div>';
    return;
  }

  data.retrieved_memories.forEach(m => {
    const card = document.createElement('div');
    card.className = 'memory-card';
    card.innerHTML = `
      <div class="memory-header">
        <span class="memory-title">[${m.artifact_type}] ${m.title}</span>
        <span class="memory-score">Relevance: ${Math.round(m.relevance_score * 100)}%</span>
      </div>
      <div class="memory-content">${m.sanitized_content}</div>
      <div class="memory-footer">Provenance: ${m.provenance_hash} • Storage: AES-256 ENCRYPTED</div>
    `;
    list.appendChild(card);
  });
}

window.addEventListener('DOMContentLoaded', init);
