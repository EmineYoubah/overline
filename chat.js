// Assistant Overline : bulle de discussion en bas de page. Les messages passent par /api/chat (relais vers Groq).
(() => {
  const PHONE = "22224646422";
  const WHATSAPP = ["22227707210", "22233044055"];

  const TEXT = {
    fr: {
      open: "Discuter avec l'assistant Overline", hint: "Je suis là, je peux vous aider !", close: "Fermer", title: "Assistant Overline", sub: "Posez-nous vos questions",
      hello: "Bonjour, je suis l'assistant d'Overline. Développement, IA, cybersécurité, réseaux, TIA, MotiveX : comment puis-je vous aider ?",
      placeholder: "Écrivez votre question", send: "Envoyer", thinking: "L'assistant écrit…",
      error: "Je ne peux pas répondre pour le moment. Contactez-nous directement : téléphone +222 24 64 64 22, ou WhatsApp +222 27 70 72 10 / +222 33 04 40 55.",
      ideas: ["Quels sont vos services ?", "Parlez-moi de TIA", "Parlez-moi de MotiveX"],
    },
    en: {
      open: "Chat with the Overline assistant", hint: "I'm here, I can help!", close: "Close", title: "Overline assistant", sub: "Ask us anything",
      hello: "Hello, I'm the Overline assistant. Software, AI, cybersecurity, networks, TIA, MotiveX: how can I help?",
      placeholder: "Type your question", send: "Send", thinking: "The assistant is typing…",
      error: "I can't answer right now. Please contact us directly: phone +222 24 64 64 22, or WhatsApp +222 27 70 72 10 / +222 33 04 40 55.",
      ideas: ["What are your services?", "Tell me about TIA", "Tell me about MotiveX"],
    },
    ar: {
      open: "تحدّث مع مساعد Overline", hint: "أنا هنا، يمكنني مساعدتك!", close: "إغلاق", title: "مساعد Overline", sub: "اطرحوا أسئلتكم",
      hello: "مرحبًا، أنا مساعد Overline. البرمجيات والذكاء الاصطناعي والأمن السيبراني والشبكات وTIA وMotiveX: كيف أساعدكم؟",
      placeholder: "اكتبوا سؤالكم", send: "إرسال", thinking: "المساعد يكتب…",
      error: "لا أستطيع الرد الآن. تواصلوا معنا مباشرة: الهاتف +222 24 64 64 22، أو واتساب +222 27 70 72 10 / +222 33 04 40 55.",
      ideas: ["ما هي خدماتكم؟", "حدّثوني عن TIA", "حدّثوني عن MotiveX"],
    },
  };
  const lang = TEXT[document.documentElement.lang] ? document.documentElement.lang : "fr";
  const t = TEXT[lang];
  const KEY = "overline-chat";

  const el = (tag, attrs = {}, ...children) => {
    const node = document.createElement(tag);
    for (const [k, v] of Object.entries(attrs)) {
      if (k === "text") node.textContent = v;
      else node.setAttribute(k, v);
    }
    node.append(...children);
    return node;
  };

  // --- construction ---------------------------------------------------------
  const toggle = el("button", { class: "chat-toggle", type: "button", "aria-label": t.open, "aria-expanded": "false", "aria-controls": "chat-panel" });
  toggle.innerHTML =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.5-4.6A8 8 0 1 1 21 12Z"/><path d="M8.5 11h7M8.5 14h4"/></svg><span class="chat-dot"></span>';

  const log = el("div", { class: "chat-log", role: "log", "aria-live": "polite" });
  const input = el("input", { class: "chat-input", type: "text", maxlength: "1000", placeholder: t.placeholder, "aria-label": t.placeholder, autocomplete: "off", enterkeyhint: "send" });
  const send = el("button", { class: "chat-send", type: "submit", "aria-label": t.send });
  send.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  const form = el("form", { class: "chat-form" }, input, send);
  const closeBtn = el("button", { class: "chat-close", type: "button", "aria-label": t.close });
  closeBtn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';

  const panel = el("section", { class: "chat-panel", id: "chat-panel", role: "dialog", "aria-label": t.title, hidden: "" },
    el("header", { class: "chat-head" },
      el("div", {}, el("strong", { text: t.title }), el("span", { text: t.sub })),
      closeBtn),
    log, form);

  const hint = el("button", { class: "chat-hint", type: "button", tabindex: "-1", "aria-hidden": "true", text: t.hint });
  const root = el("div", { class: "chat-root" }, panel, hint, toggle);
  document.body.append(root);

  // --- messages -------------------------------------------------------------
  let history = [];
  try { history = JSON.parse(sessionStorage.getItem(KEY) || "[]"); } catch { history = []; }
  const save = () => { try { sessionStorage.setItem(KEY, JSON.stringify(history.slice(-20))); } catch {} };

  // Rend les numéros d'Overline et les liens cliquables, sans jamais injecter de HTML.
  const PATTERN = /(https?:\/\/[^\s)]+)|(\+?\s?222[\s.]?\d{2}[\s.]?\d{2}[\s.]?\d{2}[\s.]?\d{2})|(\b\d{2}[\s.]\d{2}[\s.]\d{2}[\s.]\d{2}\b)/g;
  const fill = (node, text) => {
    let last = 0;
    for (const m of text.matchAll(PATTERN)) {
      node.append(text.slice(last, m.index));
      last = m.index + m[0].length;
      const digits = m[0].replace(/\D/g, "").slice(-8);
      let href = null;
      if (m[1]) href = m[1];
      else if (WHATSAPP.some((n) => n.endsWith(digits))) href = "https://wa.me/222" + digits;
      else if (PHONE.endsWith(digits)) href = "tel:+222" + digits;
      if (!href) { node.append(m[0]); continue; }
      const a = el("a", { href, text: m[0] });
      if (href.startsWith("http")) { a.target = "_blank"; a.rel = "noopener"; }
      else a.dir = "ltr";
      node.append(a);
    }
    node.append(text.slice(last));
  };

  const add = (role, text) => {
    const bubble = el("div", { class: "chat-msg " + role });
    fill(bubble, text);
    log.append(bubble);
    log.scrollTop = log.scrollHeight;
    return bubble;
  };

  const ideas = el("div", { class: "chat-ideas" });
  t.ideas.forEach((q) => {
    const b = el("button", { type: "button", text: q });
    b.addEventListener("click", () => ask(q));
    ideas.append(b);
  });

  const render = () => {
    log.replaceChildren();
    add("bot", t.hello);
    history.forEach((m) => add(m.role === "user" ? "me" : "bot", m.content));
    if (!history.length) log.append(ideas);
  };

  let busy = false;
  async function ask(text) {
    text = text.trim();
    if (!text || busy) return;
    busy = true;
    send.disabled = true;
    ideas.remove();
    input.value = "";
    add("me", text);
    history.push({ role: "user", content: text });
    const wait = add("bot wait", t.thinking);
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 50000);
    try {
      const response = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ lang, messages: history.slice(-20) }),
        signal: controller.signal,
      });
      const data = await response.json().catch(() => ({}));
      wait.remove();
      if (response.ok && data.reply) {
        history.push({ role: "assistant", content: data.reply });
        add("bot", data.reply);
      } else {
        history.pop();
        add("bot", data.reply || t.error);
      }
    } catch {
      wait.remove();
      history.pop();
      add("bot", t.error);
    } finally {
      clearTimeout(timer);
      save();
      busy = false;
      send.disabled = false;
      input.focus();
    }
  }

  form.addEventListener("submit", (e) => { e.preventDefault(); ask(input.value); });

  // --- ouverture et fermeture ----------------------------------------------
  const setOpen = (open) => {
    panel.hidden = !open;
    root.classList.toggle("open", open);
    toggle.setAttribute("aria-expanded", String(open));
    hint.classList.remove("show");
    if (open) { input.focus(); log.scrollTop = log.scrollHeight; }
  };
  toggle.addEventListener("click", () => setOpen(panel.hidden));
  hint.addEventListener("click", () => setOpen(true));

  // La bulle d'appel réapparaît régulièrement tant que la discussion n'est pas ouverte.
  const pulse = () => {
    if (!panel.hidden) return;
    hint.classList.add("show");
    setTimeout(() => hint.classList.remove("show"), 8000);
  };
  setTimeout(pulse, 3000);
  setInterval(pulse, 40000);
  closeBtn.addEventListener("click", () => { setOpen(false); toggle.focus(); });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !panel.hidden) { setOpen(false); toggle.focus(); }
  });

  render();
})();
