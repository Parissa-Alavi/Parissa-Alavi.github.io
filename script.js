document.documentElement.classList.remove("no-js");

// Mobile menu
const toggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".site-nav");
if (toggle && nav) {
  const setMenu = (open) => {
    nav.classList.toggle("open", open);
    toggle.setAttribute("aria-expanded", String(open));
  };
  toggle.addEventListener("click", () => setMenu(!nav.classList.contains("open")));
  nav.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && nav.classList.contains("open")) { setMenu(false); toggle.focus(); }
  });
}

// Project dashboard filter. Without JavaScript, every project is listed.
const filters = document.querySelector(".filters");
if (filters) {
  const buttons = [...filters.querySelectorAll("button")];
  const rows = [...document.querySelectorAll(".index tbody tr")];
  const status = document.querySelector("#filter-status");
  const matches = (row, tag) => tag === "all" || row.dataset.tags.split(" ").includes(tag);
  const apply = (tag) => {
    rows.forEach((row) => { row.hidden = !matches(row, tag); });
    buttons.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.filter === tag)));
    status.textContent = `${rows.filter((r) => !r.hidden).length} / ${rows.length}`;
  };
  buttons.forEach((b) => {
    b.querySelector("span").textContent = rows.filter((r) => matches(r, b.dataset.filter)).length;
    b.addEventListener("click", () => apply(b.dataset.filter));
  });
  filters.hidden = false;
}

// Mark the project being read in the side list
const tocLinks = [...document.querySelectorAll(".toc a")];
if (tocLinks.length && "IntersectionObserver" in window) {
  const observer = new IntersectionObserver((entries) => {
    entries.filter((e) => e.isIntersecting).forEach((e) => {
      tocLinks.forEach((a) => {
        if (a.hash === `#${e.target.id}`) a.setAttribute("aria-current", "true");
        else a.removeAttribute("aria-current");
      });
    });
  }, { rootMargin: "-15% 0px -75% 0px" });
  document.querySelectorAll(".entry").forEach((e) => observer.observe(e));
}
