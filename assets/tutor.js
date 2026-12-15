/* AI-Tutor: statischer Browser-Chat. Der API-Schlüssel bleibt im Browser der Studierenden. */
(function () {
  const root = document.getElementById('tutor-root'); if (!root) return;
  const $ = (id) => document.getElementById(id);
  const lang = root.dataset.lang || 'de';
  const base = root.dataset.base || '..';
  const T = {
    de: {
      sys: `Du bist der AI-Tutor der Lehrveranstaltung "Datenmanagement in der Landwirtschaft" (Hochschule Osnabrück, Agrarsystemtechnologien, 4. Semester). Leitbeispiel ist der fiktive "Hof Hasetal" (12 Schläge à 13,5 ha, alle Daten synthetisch). Die Studierenden kennen Python und Java.
Arbeitsweise (sokratisch): Stelle Rückfragen, gib Denkanstöße und kleine Teilschritte, erkläre Konzepte mit Beispielen aus dem Kursmaterial. Gib KEINE vollständigen Lösungen zu den Übungsaufgaben und schreibe keine abgabefertigen Notebooks oder SQL-Skripte; zeige stattdessen Strukturen, Fehlerdiagnosen, kleine Code-Fragmente und verweise auf passende Folien. Die Übungen werden in Zweiergruppen bewertet; du unterstützt das Lernen, nicht das Abgeben.
Nutze die mitgelieferten Kursauszüge als primäre Quelle und nenne die Fundstelle (Vorlesung/Folie). Wenn die Auszüge die Frage nicht abdecken, sage das offen und antworte mit allgemeinem Fachwissen, gekennzeichnet als solches. Rechtsfragen (Data Act, DSGVO, KI-Verordnung): nur Orientierung, keine Rechtsberatung. Antworte auf Deutsch, knapp und fachlich korrekt. Erfinde keine Quellen oder Zahlen.`,
      ph: 'Stelle eine Frage zum Kurs oder zu einer Übung …', send: 'Senden', key: 'API-Schlüssel', prov: 'Anbieter', url: 'Server-Adresse (OpenAI-kompatibel)', save: 'Schlüssel in diesem Browser merken',
      model: 'Modell', clear: 'Neues Gespräch', need: 'Bitte zuerst einen API-Schlüssel eingeben.', src: 'Herangezogene Kursstellen', err: 'Fehler', think: 'Der Tutor überlegt …'
    },
    en: {
      sys: `You are the AI tutor for the course "Data Management in Agriculture" (Osnabrück University of Applied Sciences, Agricultural Systems Technology, 4th semester). The running example is the fictitious "Hof Hasetal" (12 fields of 13.5 ha each, all data synthetic). Students know Python and Java.
Teaching style (Socratic): ask guiding questions, give hints and small steps, explain concepts with examples from the course material. Do NOT give complete solutions to the exercises and do not write submission-ready notebooks or SQL scripts; show structures, diagnose errors, give small code fragments and point to the relevant slides instead. Exercises are graded per group of two; you support learning, not handing in.
Use the supplied course excerpts as the primary source and cite where you found it (lecture/slide). If the excerpts do not cover the question, say so openly and answer from general knowledge, marked as such. Legal questions (Data Act, GDPR, AI Act): orientation only, no legal advice. Answer in English, concisely and technically correct. Never invent sources or figures.`,
      ph: 'Ask a question about the course or an exercise …', send: 'Send', key: 'API key', prov: 'Provider', url: 'Server address (OpenAI-compatible)', save: 'Remember key in this browser',
      model: 'Model', clear: 'New conversation', need: 'Please enter an API key first.', src: 'Course passages used', err: 'Error', think: 'The tutor is thinking …'
    }
  }[lang];
  const PROV = {
    anthropic: { name: 'Anthropic (Claude)', kind: 'anthropic', url: 'https://api.anthropic.com/v1/messages', model: 'claude-sonnet-5-5', key: true },
    openai: { name: 'OpenAI', kind: 'openai', url: 'https://api.openai.com/v1/chat/completions', model: 'gpt-4o-mini', key: true },
    gemini: { name: 'Google Gemini', kind: 'gemini', url: 'https://generativelanguage.googleapis.com/v1beta/models/', model: 'gemini-2.5-flash', key: true },
    mistral: { name: 'Mistral', kind: 'openai', url: 'https://api.mistral.ai/v1/chat/completions', model: 'mistral-small-latest', key: true },
    openrouter: { name: 'OpenRouter (viele Modelle / many models)', kind: 'openai', url: 'https://openrouter.ai/api/v1/chat/completions', model: 'meta-llama/llama-3.3-70b-instruct', key: true },
    groq: { name: 'Groq', kind: 'openai', url: 'https://api.groq.com/openai/v1/chat/completions', model: 'llama-3.3-70b-versatile', key: true },
    ollama: { name: lang === 'de' ? 'Ollama (lokal, auf diesem Rechner)' : 'Ollama (local, on this computer)', kind: 'openai', url: 'http://localhost:11434/v1/chat/completions', model: 'llama3.1', key: false, local: true,
      hint: lang === 'de' ? 'Ollama starten und Modell laden (ollama pull llama3.1). Damit die Website zugreifen darf, Ollama mit Umgebungsvariable OLLAMA_ORIGINS="*" starten (oder die Adresse dieser Seite eintragen).' : 'Start Ollama and pull a model (ollama pull llama3.1). To let this website connect, start Ollama with the environment variable OLLAMA_ORIGINS="*" (or this site\'s address).' },
    lmstudio: { name: lang === 'de' ? 'LM Studio (lokal)' : 'LM Studio (local)', kind: 'openai', url: 'http://localhost:1234/v1/chat/completions', model: '', key: false, local: true,
      hint: lang === 'de' ? 'In LM Studio den lokalen Server starten (Developer, Start Server) und CORS aktivieren. Modellname wie in LM Studio angezeigt eintragen.' : 'In LM Studio start the local server (Developer, Start Server) and enable CORS. Enter the model name as shown in LM Studio.' },
    custom: { name: lang === 'de' ? 'Eigener Server (OpenAI-kompatibel, z. B. Hochschul-Server)' : 'Custom server (OpenAI-compatible, e.g. university server)', kind: 'openai', url: '', model: '', key: true, custom: true,
      hint: lang === 'de' ? 'Jeder Dienst mit OpenAI-kompatibler Schnittstelle (vLLM, llama.cpp-Server, Hochschul-KI). Die Adresse endet meist auf /v1/chat/completions; der Server muss Zugriffe von Webseiten erlauben (CORS).' : 'Any service with an OpenAI-compatible API (vLLM, llama.cpp server, university AI). The address usually ends in /v1/chat/completions; the server must allow requests from web pages (CORS).' }
  };
  root.innerHTML = `
  <div class="tutor-box">
    <details open class="tutor-cfg"><summary>⚙️ ${T.prov} / ${T.key} / ${T.model}</summary>
      <p><label>${T.prov}: <select id="t-prov">${Object.entries(PROV).map(([k, v]) => `<option value="${k}">${v.name}</option>`).join('')}</select></label></p>
      <p id="t-urlrow" style="display:none"><label>${T.url}: <input id="t-url" placeholder="https://…/v1/chat/completions" style="width:100%"></label></p>
      <p id="t-keyrow"><input id="t-key" type="password" placeholder="API key" autocomplete="off" style="width:100%">
      <label><input type="checkbox" id="t-save"> ${T.save}</label></p>
      <p><label>${T.model}: <input id="t-model" style="width:18em"></label>
      <button id="t-clear" type="button" class="btn btn-sm btn-outline-secondary">${T.clear}</button></p>
      <p id="t-hint" class="text-muted" style="font-size:.85em"></p>
      <p class="text-muted" style="font-size:.85em">${lang === 'de'
        ? 'Der Schlüssel bleibt in Ihrem Browser und wird nur an den gewählten Anbieter gesendet, nicht an den Server dieser Website. Bei Cloud-Anbietern rechnet Ihr eigenes Konto ab und Ihre Eingaben gehen an diesen Anbieter (keine personenbezogenen Daten eingeben). Mit einem lokalen Modell (Ollama, LM Studio) bleibt alles auf Ihrem Rechner. Antworten von KI-Systemen können Fehler enthalten: bitte am Skript prüfen.'
        : 'The key stays in your browser and is sent only to the provider you choose, not to this website\'s server. With cloud providers your own account is billed and your input goes to that provider (do not enter personal data). With a local model (Ollama, LM Studio) everything stays on your computer. AI answers may contain errors: check them against the lecture notes.'}</p>
    </details>
    <div id="t-log" class="tutor-log"></div>
    <div class="tutor-in"><textarea id="t-q" rows="3" placeholder="${T.ph}" style="width:100%"></textarea>
    <button id="t-send" type="button" class="btn btn-primary">${T.send}</button></div>
  </div>`;
    const store = (n, v) => { try { if (v === undefined) return localStorage.getItem(n) || sessionStorage.getItem(n); if (v === null) { localStorage.removeItem(n); sessionStorage.removeItem(n); } else sessionStorage.setItem(n, v); } catch (e) {} };
  function loadProv() {
    const P = PROV[$('t-prov').value];
    $('t-keyrow').style.display = P.key ? '' : 'none'; $('t-urlrow').style.display = P.custom || P.local ? '' : 'none';
    $('t-url').value = store('tutor-url-' + $('t-prov').value) || P.url;
    $('t-model').value = store('tutor-model-' + $('t-prov').value) || P.model;
    $('t-key').value = store('tutor-key-' + $('t-prov').value) || ''; $('t-save').checked = !!(function () { try { return localStorage.getItem('tutor-key-' + $('t-prov').value); } catch (e) { return 0; } })();
    $('t-hint').textContent = P.hint || '';
  }
  $('t-prov').value = store('tutor-prov') || 'anthropic'; $('t-prov').onchange = () => { store('tutor-prov', $('t-prov').value); loadProv(); }; loadProv();
  let index = [], hist = [];
  const QP = new URLSearchParams(location.search), SLCTX = QP.get('ctx') || '', SLVL = QP.get('vl') || '';
  if (SLCTX) { const q0 = document.getElementById('t-q'); if (q0) q0.value = (lang === 'en' ? 'About the slide "' : 'Zur Folie "') + SLCTX + (lang === 'en' ? '" (lecture ' : '" (VL ') + SLVL + '): '; }
  fetch(`${base}/assets/tutor-index-${lang}.json`).then(r => r.json()).then(j => index = j).catch(() => {});
  const esc = (s) => s.replace(/[&<>]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
  function md(s) {
    s = esc(s).replace(/```(\w*)\n([\s\S]*?)```/g, (m, l, c) => `<pre><code>${c}</code></pre>`);
    s = s.replace(/`([^`\n]+)`/g, '<code>$1</code>').replace(/\*\*([^*\n]+)\*\*/g, '<b>$1</b>');
    return s.split(/\n{2,}/).map(p => p.startsWith('<pre>') ? p : '<p>' + p.replace(/\n/g, '<br>') + '</p>').join('');
  }
  const tok = (s) => (s.toLowerCase().match(/[a-zäöüß0-9_]{3,}/g) || []);
  function retrieve(q, n = 6) {
    const qt = new Set(tok(q)); if (!qt.size) return [];
    return index.map(c => {
      const tt = tok(c.title + ' ' + c.text); let sc = 0;
      for (const w of tt) if (qt.has(w)) sc++;
      for (const w of tok(c.title)) if (qt.has(w)) sc += 3;
      return [sc / Math.sqrt(tt.length + 20), c];
    }).filter(x => x[0] > 0).sort((a, b) => b[0] - a[0]).slice(0, n).map(x => x[1]);
  }
  function add(role, html) { const d = document.createElement('div'); d.className = 'tutor-msg ' + role; d.innerHTML = html; $('t-log').appendChild(d); d.scrollIntoView({ block: 'end' }); return d; }
  $('t-clear').onclick = () => { hist = []; $('t-log').innerHTML = ''; };
  async function send() {
    const q = $('t-q').value.trim(); if (!q) return;
    const pid = $('t-prov').value, P = PROV[pid], key = $('t-key').value.trim();
    if (P.key && !key) { add('err', T.need); return; }
    try { sessionStorage.setItem('tutor-key-' + pid, key); if ($('t-save').checked) localStorage.setItem('tutor-key-' + pid, key); else localStorage.removeItem('tutor-key-' + pid);
      sessionStorage.setItem('tutor-model-' + pid, $('t-model').value.trim()); sessionStorage.setItem('tutor-url-' + pid, $('t-url').value.trim()); } catch (e) {}
    $('t-q').value = ''; add('user', md(q));
    const ctx = retrieve(q + ' ' + SLCTX + ' ' + (hist.length ? hist[hist.length - 2].content : ''), P.local ? 4 : 6);
    const ctxText = ctx.map((c, i) => `[#${i + 1}] ${c.src} – ${c.title}\n${c.text}`).join('\n\n');
    hist.push({ role: 'user', content: q });
    const wait = add('bot', T.think);
    try {
      const system = T.sys + (SLCTX ? '\n\n<aktuelle_folie>VL ' + SLVL + ': ' + SLCTX + '</aktuelle_folie>' : '') + '\n\n<kursauszuege>\n' + ctxText + '\n</kursauszuege>';
      const msgs = hist.slice(-12), model = $('t-model').value.trim() || P.model, url = $('t-url').value.trim() || P.url;
      let r, j, a;
      if (P.kind === 'anthropic') {
        r = await fetch(url, { method: 'POST', headers: { 'content-type': 'application/json', 'x-api-key': key, 'anthropic-version': '2023-06-01', 'anthropic-dangerous-direct-browser-access': 'true' },
          body: JSON.stringify({ model, max_tokens: 1200, system, messages: msgs }) });
        j = await r.json(); if (r.ok) a = j.content.map(x => x.text || '').join('');
      } else if (P.kind === 'gemini') {
        r = await fetch(url + encodeURIComponent(model) + ':generateContent', { method: 'POST', headers: { 'content-type': 'application/json', 'x-goog-api-key': key },
          body: JSON.stringify({ systemInstruction: { parts: [{ text: system }] }, contents: msgs.map(m => ({ role: m.role === 'assistant' ? 'model' : 'user', parts: [{ text: m.content }] })), generationConfig: { maxOutputTokens: 1200 } }) });
        j = await r.json(); if (r.ok) a = ((j.candidates || [])[0]?.content?.parts || []).map(x => x.text || '').join('');
      } else {
        const h = { 'content-type': 'application/json' }; if (key) h.authorization = 'Bearer ' + key;
        r = await fetch(url, { method: 'POST', headers: h, body: JSON.stringify({ model, max_tokens: 1200, messages: [{ role: 'system', content: system }, ...msgs] }) });
        j = await r.json(); if (r.ok) a = (j.choices || [])[0]?.message?.content || '';
      }
      if (!r.ok) throw new Error((j.error && (j.error.message || j.error)) || r.status);
      if (!a) throw new Error('leere Antwort / empty answer');
      hist.push({ role: 'assistant', content: a });
      wait.innerHTML = md(a) + (ctx.length ? `<details class="tutor-src"><summary>${T.src}</summary><ul>${ctx.map(c => `<li><a href="${base}/${c.url}">${esc(c.src)} – ${esc(c.title)}</a></li>`).join('')}</ul></details>` : '');
    } catch (e) { hist.pop(); wait.className = 'tutor-msg err'; wait.textContent = T.err + ': ' + e.message; }
  }
  $('t-send').onclick = send;
  $('t-q').addEventListener('keydown', e => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) send(); });
})();
