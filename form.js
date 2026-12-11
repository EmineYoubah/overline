// Envoi du questionnaire TIA. Les réponses restent à l'écran tant que l'envoi n'a pas réussi.
const form = document.getElementById("questionnaire");
const send = document.getElementById("q-send");
const error = document.getElementById("q-error");
const done = document.getElementById("q-done");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  error.hidden = true;
  send.disabled = true;

  const answers = {};
  for (const [key, value] of new FormData(form)) {
    if (key === "website" || !value.trim()) continue;
    const box = form.querySelector(`input[type="checkbox"][name="${key}"]`);
    if (box) (answers[key] ||= []).push(value);
    else answers[key] = value.trim();
  }

  try {
    const response = await fetch("/api/questionnaire", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ lang: document.documentElement.lang, website: form.website.value, answers }),
    });
    if (!response.ok) throw new Error(response.status);
    form.hidden = true;
    done.hidden = false;
    done.focus();
  } catch {
    error.hidden = false;
    send.disabled = false;
  }
});
