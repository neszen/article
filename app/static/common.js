// Shared helpers for both pages.
const CATEGORY_STYLE = {
  Health:     { emoji: "😴", bg: "linear-gradient(135deg,#312e81,#1e1b4b)" },
  Pets:       { emoji: "🐶", bg: "linear-gradient(135deg,#7c2d12,#431407)" },
  Finance:    { emoji: "💰", bg: "linear-gradient(135deg,#14532d,#052e16)" },
  DIY:        { emoji: "🚲", bg: "linear-gradient(135deg,#0c4a6e,#082f49)" },
  Food:       { emoji: "☕", bg: "linear-gradient(135deg,#713f12,#422006)" },
  Fitness:    { emoji: "🏃", bg: "linear-gradient(135deg,#7f1d1d,#450a0a)" },
  Gardening:  { emoji: "🍅", bg: "linear-gradient(135deg,#3f6212,#1a2e05)" },
  Education:  { emoji: "📚", bg: "linear-gradient(135deg,#701a75,#4a044e)" },
  Career:     { emoji: "💻", bg: "linear-gradient(135deg,#334155,#1e293b)" },
  Technology: { emoji: "🐍", bg: "linear-gradient(135deg,#155e75,#083344)" },
  Travel:     { emoji: "🗾", bg: "linear-gradient(135deg,#831843,#500724)" },
};
const DEFAULT_STYLE = { emoji: "📝", bg: "linear-gradient(135deg,#374151,#1f2937)" };
const styleFor = (cat) => CATEGORY_STYLE[cat] || DEFAULT_STYLE;

function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

function highlight(text, q) {
  const safe = escapeHtml(text);
  if (!q) return safe;
  const re = new RegExp("(" + escapeHtml(q).replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "gi");
  return safe.replace(re, "<mark>$1</mark>");
}

const readTime = (text) => Math.max(1, Math.round(text.split(/\s+/).length / 200)) + " min read";
const fmtDate = (iso) => new Date(iso).toLocaleDateString("en-US", { month: "short", day: "numeric", year: "numeric" });

function excerpt(content, q) {
  // In keyword mode, show the paragraph that contains the match.
  const paras = content.split(/\n\s*\n/);
  const hit = q && paras.find(p => p.toLowerCase().includes(q.toLowerCase()));
  let text = hit || paras[0];
  if (text.length > 170) text = text.slice(0, 170).replace(/\s+\S*$/, "") + "…";
  return text;
}

function cardHtml(a, q = "") {
  const st = styleFor(a.category);
  const score = a.score !== undefined ? `<span class="score">${Math.round(a.score * 100)}% match</span>` : "";
  return `
    <a class="card" href="/articles/${a.id}">
      <div class="cover" style="background:${st.bg}">${st.emoji}${score}</div>
      <div class="card-body">
        <div class="tag">${escapeHtml(a.category)}</div>
        <h3>${highlight(a.title, q)}</h3>
        <p>${highlight(excerpt(a.content, q), q)}</p>
        <div class="byline">${escapeHtml(a.author)} · ${readTime(a.content)}</div>
      </div>
    </a>`;
}
