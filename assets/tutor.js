/* AI-Tutor: statischer Browser-Chat. Der API-Schlüssel bleibt im Browser der Studierenden. */
(function () {
  const root = document.getElementById('tutor-root'); if (!root) return;
  const lang = root.dataset.lang || 'de';
  const base = root.dataset.base || '..';
  const T = {
    de: {
      sys: `Du bist der AI-Tutor der Lehrveranstaltung "Datenmanagement in der Landwirtschaft" (Hochschule Osnabrück, Agrarsystemtechnologien, 4. Semester). Leitbeispiel ist der fiktive "Hof Hasetal" (12 Schläge à 13,5 ha, alle Daten synthetisch). Die Studierenden kennen Python und Java.
Arbeitsweise (sokratisch): Stelle Rückfragen, gib Denkanstöße und kleine Teilschritte, erkläre Konzepte mit Beispielen aus dem Kursmaterial. Gib KEINE vollständigen Lösungen zu den Übungsaufgaben und schreibe keine abgabefertigen Notebooks oder SQL-Skripte; zeige stattdessen Strukturen, Fehlerdiagnosen, kleine Code-Fragmente und verweise auf passende Folien. Die Übungen werden in Zweiergruppen bewertet; du unterstützt das Lernen, nicht das Abgeben.
Nutze die mitgelieferten Kursauszüge als primäre Quelle und nenne die Fundstelle (Vorlesung/Folie). Wenn die Auszüge die Frage nicht abdecken, sage das offen und antworte mit allgemeinem Fachwissen, gekennzeichnet als solches. Rechtsfragen (Data Act, DSGVO, KI-Verordnung): nur Orientierung, keine Rechtsberatung. Antworte auf Deutsch, knapp und fachlich korrekt. Erfinde keine Quellen oder Zahlen.`,
      ph: 'Stelle eine Frage zum Kurs oder zu einer Übung …', send: 'Senden', key: 'Anthropic-API-Schlüssel', save: 'Schlüssel in diesem Browser merken',
      model: 'Modell', clear: 'Neues Gespräch', need: 'Bitte zuerst einen API-Schlüssel eingeben.', src: 'Herangezogene Kursstellen', err: 'Fehler', think: 'Der Tutor überlegt …'
    },
    en: {
      sys: `You are the AI tutor for the course "Data Management in Agriculture" (Osnabrück University of Applied Sciences, Agricultural Systems Technology, 4th semester). The running example is the fictitious "Hof Hasetal" (12 fields of 13.5 ha each, all data synthetic). Students know Python and Java.
Teaching style (Socratic): ask guiding questions, give hints and small steps, explain concepts with examples from the course material. Do NOT give complete solutions to the exercises and do not write submission-ready notebooks or SQL scripts; show structures, diagnose errors, give small code fragments and point to the relevant slides instead. Exercises are graded per group of two; you support learning, not handing in.
Use the supplied course excerpts as the primary source and cite where you found it (lecture/slide). If the excerpts do not cover the question, say so openly and answer from general knowledge, marked as such. Legal questions (Data Act, GDPR, AI Act): orientation only, no legal advice. Answer in English, concisely and technically correct. Never invent sources or figures.`,
      ph: 'Ask a question about the course or an exercise …', send: 'Send', key: 'Anthropic API key', save: 'Remember key in this browser',
      model: 'Model', clear: 'New conversation', need: 'Please enter an API key first.', src: 'Course passages used', err: 'Error', think: 'The tutor is thinking …'
    }
  }[lang];
  root.innerHTML = `
  <div class="tutor-box">
    <details open class="tutor-cfg"><summary>⚙️ ${T.key} / ${T.model}</summary>
      <p><input id="t-key" type="password" placeholder="sk-ant-…" autocomplete="off" style="width:100%">
      <label><input type="checkbox" id="t-save"> ${T.save}</label></p>
      <p><label>${T.model}: <input id="t-model" value="claude-sonnet-5-5" style="width:16em"></label>
      <button id="t-clear" type="button" class="btn btn-sm btn-outline-secondary">${T.clear}</button></p>
      <p class="text-muted" style="font-size:.85em">${lang === 'de'
        ? 'Der Schlüssel wird nur an api.anthropic.com gesendet und nicht auf dem Server dieser Website gespeichert. Die Nutzung wird über Ihr eigenes Anthropic-Konto abgerechnet. Antworten von KI-Systemen können Fehler enthalten – prüfen Sie sie anhand des Skripts.'
        : 'The key is sent only to api.anthropic.com and is not stored on this website\'s server. Usage is billed to your own Anthropic account. AI answers may contain errors – check them against the lecture notes.'}</p>
    </details>
    <div id="t-log" class="tutor-log"></div>
    <div class="tutor-in"><textarea id="t-q" rows="3" placeholder="${T.ph}" style="width:100%"></textarea>
    <button id="t-send" type="button" class="btn btn-primary">${T.send}</button></div>
  </div>`;
  const $ = (id) => document.getElementById(id);
  try { const k = localStorage.getItem('tutor-key') || sessionStorage.getItem('tutor-key'); if (k) { $('t-key').value = k; $('t-save').checked = !!localStorage.getItem('tutor-key'); } } catch (e) {}
  let index = [], hist = [];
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
    const key = $('t-key').value.trim(); if (!key) { add('err', T.need); return; }
    try { sessionStorage.setItem('tutor-key', key); if ($('t-save').checked) localStorage.setItem('tutor-key', key); else localStorage.removeItem('tutor-key'); } catch (e) {}
    $('t-q').value = ''; add('user', md(q));
    const ctx = retrieve(q + ' ' + (hist.length ? hist[hist.length - 2].content : ''));
    const ctxText = ctx.map((c, i) => `[#${i + 1}] ${c.src} – ${c.title}\n${c.text}`).join('\n\n');
    hist.push({ role: 'user', content: q });
    const wait = add('bot', T.think);
    try {
      const r = await fetch('https://api.anthropic.com/v1/messages', {
        method: 'POST',
        headers: { 'content-type': 'application/json', 'x-api-key': key, 'anthropic-version': '2023-06-01', 'anthropic-dangerous-direct-browser-access': 'true' },
        body: JSON.stringify({ model: $('t-model').value.trim() || 'claude-sonnet-5-5', max_tokens: 1200,
          system: T.sys + '\n\n<kursauszuege>\n' + ctxText + '\n</kursauszuege>',
          messages: hist.slice(-12) })
      });
      const j = await r.json();
      if (!r.ok) throw new Error((j.error && j.error.message) || r.status);
      const a = j.content.map(x => x.text || '').join('');
      hist.push({ role: 'assistant', content: a });
      wait.innerHTML = md(a) + (ctx.length ? `<details class="tutor-src"><summary>${T.src}</summary><ul>${ctx.map(c => `<li><a href="${base}/${c.url}">${esc(c.src)} – ${esc(c.title)}</a></li>`).join('')}</ul></details>` : '');
    } catch (e) { hist.pop(); wait.className = 'tutor-msg err'; wait.textContent = T.err + ': ' + e.message; }
  }
  $('t-send').onclick = send;
  $('t-q').addEventListener('keydown', e => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) send(); });
})();
