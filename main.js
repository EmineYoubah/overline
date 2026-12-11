// À renseigner : coordonnées de contact (laisser vide pour masquer le bouton).
const CONTACT = {
  email: "overline.ofice@gmail.com",
  whatsapp: "22222646424", // numéro international sans + ni espaces
};

const mail = document.getElementById("mail-link");
const wa = document.getElementById("wa-link");
const missing = document.getElementById("contact-missing");

if (CONTACT.email && mail) {
  mail.href = "mailto:" + CONTACT.email;
  mail.hidden = false;
}
if (CONTACT.whatsapp && wa) {
  wa.href = "https://wa.me/" + CONTACT.whatsapp.replace(/\D/g, "");
  wa.target = "_blank";
  wa.rel = "noopener";
  wa.hidden = false;
}
if (!CONTACT.email && !CONTACT.whatsapp && missing) missing.hidden = false;

document.getElementById("year").textContent = new Date().getFullYear();

// En-tête transparent sur le hero, plein ensuite.
const header = document.getElementById("header");
const onScroll = () => header.classList.toggle("solid", window.scrollY > 24);
onScroll();
window.addEventListener("scroll", onScroll, { passive: true });

const btn = document.getElementById("menu-btn");
const nav = document.getElementById("nav");
btn.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  btn.setAttribute("aria-expanded", String(open));
  header.classList.toggle("solid", open || window.scrollY > 24);
});
nav.addEventListener("click", (e) => {
  if (e.target.closest("a")) {
    nav.classList.remove("open");
    btn.setAttribute("aria-expanded", "false");
    onScroll();
  }
});

document.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && nav.classList.contains("open")) {
    nav.classList.remove("open");
    btn.setAttribute("aria-expanded", "false");
    btn.focus();
    onScroll();
  }
});
