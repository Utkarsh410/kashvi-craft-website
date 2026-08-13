/* =========================================================================
   KASHVI CRAFT — SITE LOGIC
   Renders products/gallery/testimonials from js/data.js and wires up
   navigation, the product modal, the gallery lightbox, WhatsApp links
   and the enquiry form. No build step, no backend required.
   ========================================================================= */

document.addEventListener("DOMContentLoaded", () => {
  initNav();
  initWhatsappLinks();
  initFooterYear();
  initEnquiryForm();

  renderCategories("categoryGrid");
  renderFeaturedProducts("featuredGrid");
  renderProductShop("productGrid", "filterBar");
  renderTestimonials("testimonialGrid");
  renderGallery("galleryGrid"); // full gallery on gallery.html; no-op elsewhere
  renderInstaStrip("instaStrip");
  renderContactBlocks();

  hydrateImages(document);
});

/* ------------------------------- HELPERS ------------------------------- */

function formatPrice(amount) {
  return "₹" + Number(amount).toLocaleString("en-IN");
}

function priceLabel(product) {
  if (product.priceOnRequest) return "Price on request";
  return formatPrice(product.price);
}

function categoryName(id) {
  const cat = CATEGORIES.find(c => c.id === id);
  return cat ? cat.name : id;
}

/* Cycles through 5 placeholder gradients so cards don't look repetitive */
function phIndexFor(seed) {
  let hash = 0;
  const str = String(seed);
  for (let i = 0; i < str.length; i++) hash = (hash * 31 + str.charCodeAt(i)) % 5;
  return hash + 1;
}

/* Builds a media container that shows a themed placeholder until (and unless)
   the real photo at `src` successfully loads — see hydrateImages(). */
function mediaMarkup(src, alt, seed, icon) {
  const idx = phIndexFor(seed);
  const safeAlt = escapeHtml(alt);
  return `<div class="media-slot" data-src="${src || ""}" data-alt="${safeAlt}">
      <div class="placeholder-img ph-${idx}">
        <span class="ph-icon">${icon || "🎨"}</span>
        <span>${safeAlt}</span>
      </div>
    </div>`;
}

function hydrateImages(scope) {
  const slots = (scope || document).querySelectorAll(".media-slot[data-src]");
  slots.forEach(slot => {
    const src = slot.getAttribute("data-src");
    if (!src) return;
    const probe = new Image();
    probe.onload = () => {
      slot.innerHTML = "";
      const img = document.createElement("img");
      img.src = src;
      img.alt = slot.getAttribute("data-alt") || "";
      img.loading = "lazy";
      slot.appendChild(img);
      slot.classList.add("has-img");
    };
    probe.onerror = () => { /* keep placeholder — photo not added yet */ };
    probe.src = src;
  });
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str == null ? "" : String(str);
  return div.innerHTML;
}

/* --------------------------------- NAV --------------------------------- */

function initNav() {
  const toggle = document.getElementById("navToggle");
  const links = document.getElementById("navLinks");
  if (toggle && links) {
    toggle.addEventListener("click", () => {
      toggle.classList.toggle("open");
      links.classList.toggle("open");
    });
    links.querySelectorAll("a").forEach(a => a.addEventListener("click", () => {
      toggle.classList.remove("open");
      links.classList.remove("open");
    }));
  }

  const current = (document.body.getAttribute("data-page") || "").toLowerCase();
  document.querySelectorAll(".nav-links a[data-nav]").forEach(a => {
    if (a.getAttribute("data-nav") === current) a.classList.add("active");
  });
}

/* ------------------------------ WHATSAPP ------------------------------ */

function initWhatsappLinks() {
  const defaultMsg = `Hi ${SITE_CONFIG.businessName}! I'd like to know more about your handmade gifts.`;
  document.querySelectorAll("[data-whatsapp]").forEach(el => {
    el.href = buildWhatsAppLink(defaultMsg);
    el.target = "_blank";
    el.rel = "noopener";
  });
  document.querySelectorAll("[data-instagram]").forEach(el => { el.href = SITE_CONFIG.social.instagram; el.target = "_blank"; el.rel = "noopener"; });
  document.querySelectorAll("[data-youtube]").forEach(el => { el.href = SITE_CONFIG.social.youtube; el.target = "_blank"; el.rel = "noopener"; });
  document.querySelectorAll("[data-facebook]").forEach(el => { el.href = SITE_CONFIG.social.facebook; el.target = "_blank"; el.rel = "noopener"; });
  document.querySelectorAll("[data-threads]").forEach(el => { el.href = SITE_CONFIG.social.threads; el.target = "_blank"; el.rel = "noopener"; });
  document.querySelectorAll("[data-email]").forEach(el => { el.href = `mailto:${SITE_CONFIG.email}`; el.textContent = el.textContent || SITE_CONFIG.email; });
  document.querySelectorAll("[data-location-text]").forEach(el => { el.textContent = SITE_CONFIG.location; });
}

function initFooterYear() {
  document.querySelectorAll("[data-year]").forEach(el => { el.textContent = new Date().getFullYear(); });
}

/* ----------------------------- CATEGORIES ----------------------------- */

function renderCategories(containerId) {
  const el = document.getElementById(containerId);
  if (!el) return;
  el.innerHTML = CATEGORIES.map(cat => `
    <a class="category-card" href="shop.html?category=${cat.id}">
      <div class="icon">${cat.icon}</div>
      <h3>${escapeHtml(cat.name)}</h3>
    </a>
  `).join("");
}

/* ------------------------------- PRODUCTS ------------------------------- */

function productCardMarkup(product) {
  const cat = categoryName(product.category);
  return `
    <article class="product-card" data-id="${product.id}">
      <div class="product-media">
        ${product.badge ? `<span class="product-badge">${escapeHtml(product.badge)}</span>` : ""}
        ${mediaMarkup(product.image, product.name, product.id, "🎁")}
      </div>
      <div class="product-body">
        <span class="product-cat">${escapeHtml(cat)}</span>
        <h3>${escapeHtml(product.name)}</h3>
        <p class="product-desc">${escapeHtml(product.description)}</p>
        <div class="product-footer">
          <span class="product-price">${priceLabel(product)}</span>
          <button class="btn btn-outline btn-sm" type="button">View</button>
        </div>
      </div>
    </article>
  `;
}

function renderFeaturedProducts(containerId) {
  const el = document.getElementById(containerId);
  if (!el) return;
  const featured = PRODUCTS.filter(p => p.featured);
  el.innerHTML = featured.map(productCardMarkup).join("");
  attachProductCardEvents(el);
}

function renderProductShop(gridId, filterBarId) {
  const grid = document.getElementById(gridId);
  if (!grid) return;

  const params = new URLSearchParams(window.location.search);
  const initialCategory = params.get("category") || "all";

  const filterBar = document.getElementById(filterBarId);
  if (filterBar) {
    const chips = [{ id: "all", name: "All Products" }, ...CATEGORIES].map(cat => `
      <button class="filter-chip ${cat.id === initialCategory ? "active" : ""}" data-filter="${cat.id}" type="button">
        ${escapeHtml(cat.name)}
      </button>
    `).join("");
    filterBar.innerHTML = chips;
    filterBar.addEventListener("click", (e) => {
      const btn = e.target.closest(".filter-chip");
      if (!btn) return;
      filterBar.querySelectorAll(".filter-chip").forEach(c => c.classList.remove("active"));
      btn.classList.add("active");
      renderFilteredGrid(grid, btn.getAttribute("data-filter"));
    });
  }

  renderFilteredGrid(grid, initialCategory);
}

function renderFilteredGrid(grid, categoryId) {
  const list = categoryId === "all" ? PRODUCTS : PRODUCTS.filter(p => p.category === categoryId);
  grid.innerHTML = list.length
    ? list.map(productCardMarkup).join("")
    : `<p style="grid-column:1/-1;text-align:center;color:var(--color-text-muted);padding:40px 0;">No products in this category yet — check back soon!</p>`;
  attachProductCardEvents(grid);
  hydrateImages(grid);
}

function attachProductCardEvents(scope) {
  scope.querySelectorAll(".product-card").forEach(card => {
    card.addEventListener("click", () => openProductModal(card.getAttribute("data-id")));
  });
}

/* --------------------------------- MODAL --------------------------------- */

function openProductModal(productId) {
  const product = PRODUCTS.find(p => p.id === productId);
  if (!product) return;

  const overlay = document.getElementById("productModal");
  if (!overlay) return;

  overlay.querySelector(".modal-body").innerHTML = `
    <div class="modal-media">${mediaMarkup(product.image, product.name, product.id, "🎁")}</div>
    <div class="modal-body-inner" style="padding:26px;">
      <span class="product-cat">${escapeHtml(categoryName(product.category))}</span>
      <h2>${escapeHtml(product.name)}</h2>
      <p class="product-desc">${escapeHtml(product.description)}</p>
      <div class="modal-price-row">
        <span class="product-price">${priceLabel(product)}</span>
        ${product.customizable ? `<span class="filter-chip active" style="pointer-events:none;">Customizable</span>` : ""}
      </div>
      <label class="custom-note-label" for="customNote">Add your customization details (names, colours, occasion, photo reference, etc.)</label>
      <textarea id="customNote" class="custom-note" placeholder="E.g. Add 'Happy Anniversary Mom & Dad' and use pink + gold colours..."></textarea>
      <a href="#" id="modalWhatsappBtn" class="btn btn-whatsapp btn-block" target="_blank" rel="noopener">
        💬 Order / Enquire on WhatsApp
      </a>
    </div>
  `;

  // Fix: modal-media wrapper shouldn't get double padding from modal-body-inner
  const mediaEl = overlay.querySelector(".modal-media");
  mediaEl.style.borderRadius = "0";

  const waBtn = overlay.querySelector("#modalWhatsappBtn");
  const noteEl = overlay.querySelector("#customNote");
  const updateWaLink = () => {
    const note = noteEl.value.trim();
    let msg = `Hi ${SITE_CONFIG.businessName}! I'm interested in "${product.name}" (${priceLabel(product)}).`;
    if (note) msg += `\n\nCustomization details: ${note}`;
    waBtn.href = buildWhatsAppLink(msg);
  };
  noteEl.addEventListener("input", updateWaLink);
  updateWaLink();

  hydrateImages(overlay);
  overlay.classList.add("open");
  document.body.style.overflow = "hidden";
}

function closeProductModal() {
  const overlay = document.getElementById("productModal");
  if (!overlay) return;
  overlay.classList.remove("open");
  document.body.style.overflow = "";
}

document.addEventListener("click", (e) => {
  if (e.target.matches("#productModal .modal-close") || e.target.matches("#productModal.modal-overlay")) {
    closeProductModal();
  }
  if (e.target.matches("#lightbox .lightbox-close") || e.target.matches("#lightbox.lightbox-overlay")) {
    closeLightbox();
  }
});
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") { closeProductModal(); closeLightbox(); }
});

/* -------------------------------- GALLERY -------------------------------- */

function renderGallery(containerId, limit) {
  const el = document.getElementById(containerId);
  if (!el) return;
  const items = limit ? GALLERY.slice(0, limit) : GALLERY;
  el.innerHTML = items.map((item, i) => `
    <div class="gallery-item" data-src="${item.image}" data-caption="${escapeHtml(item.caption)}">
      ${mediaMarkup(item.image, item.caption, "gallery-" + i, "📷")}
      <div class="gallery-caption">${escapeHtml(item.caption)}</div>
    </div>
  `).join("");

  el.querySelectorAll(".gallery-item").forEach(item => {
    item.addEventListener("click", () => openLightbox(item.getAttribute("data-src"), item.getAttribute("data-caption")));
  });
  hydrateImages(el);
}

function openLightbox(src, caption) {
  const lb = document.getElementById("lightbox");
  if (!lb) return;
  const img = lb.querySelector("img");
  const probe = new Image();
  probe.onload = () => { img.src = src; };
  probe.onerror = () => { img.removeAttribute("src"); };
  probe.src = src;
  lb.querySelector(".lightbox-caption").textContent = caption || "";
  lb.classList.add("open");
}
function closeLightbox() {
  const lb = document.getElementById("lightbox");
  if (lb) lb.classList.remove("open");
}

/* ------------------------------ INSTAGRAM STRIP ------------------------------ */

function renderInstaStrip(containerId) {
  const el = document.getElementById(containerId);
  if (!el) return;
  const items = GALLERY.slice(0, 6);
  el.innerHTML = items.map((item, i) => `
    <a href="${SITE_CONFIG.social.instagram}" target="_blank" rel="noopener">
      ${mediaMarkup(item.image, item.caption, "insta-" + i, "📸")}
    </a>
  `).join("");
  hydrateImages(el);
}

/* ------------------------------ TESTIMONIALS ------------------------------ */

function renderTestimonials(containerId) {
  const el = document.getElementById(containerId);
  if (!el) return;
  el.innerHTML = TESTIMONIALS.map(t => `
    <div class="testimonial-card">
      <span class="quote-mark">"</span>
      <div class="stars">${"★".repeat(t.rating)}${"☆".repeat(5 - t.rating)}</div>
      <p class="testimonial-text">"${escapeHtml(t.text)}"</p>
      <p class="testimonial-name">— ${escapeHtml(t.name)}</p>
    </div>
  `).join("");
}

/* -------------------------------- CONTACT -------------------------------- */

function renderContactBlocks() {
  document.querySelectorAll("[data-contact-whatsapp]").forEach(el => { el.textContent = "+" + SITE_CONFIG.whatsappNumber; });
  document.querySelectorAll("[data-contact-email]").forEach(el => { el.textContent = SITE_CONFIG.email; });
  document.querySelectorAll("[data-contact-instagram]").forEach(el => { el.textContent = "@" + SITE_CONFIG.social.instagram.split("/").pop(); });
}

function initEnquiryForm() {
  const form = document.getElementById("enquiryForm");
  if (!form) return;
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const data = new FormData(form);
    const name = (data.get("name") || "").toString().trim();
    const phone = (data.get("phone") || "").toString().trim();
    const category = (data.get("category") || "").toString();
    const details = (data.get("details") || "").toString().trim();

    let msg = `Hi ${SITE_CONFIG.businessName}! My name is ${name || "___"}.`;
    if (category) msg += `\nI'm interested in: ${category}.`;
    if (details) msg += `\nDetails: ${details}`;
    if (phone) msg += `\nYou can reach me at: ${phone}`;

    window.open(buildWhatsAppLink(msg), "_blank");
    form.reset();
  });
}
