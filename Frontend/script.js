/* ============================================================
   Event Management with Ticket Booking Platform
   Shared JavaScript - script.js
   Fetch API integration with Django REST backend
   ============================================================ */

const API_BASE = "http://127.0.0.1:8000";

/* ---------- API helpers (Fetch API) ---------- */

async function apiGet(path, params = {}) {
  const url = new URL(API_BASE + path);
  Object.entries(params).forEach(([k, v]) => {
    if (v !== undefined && v !== null && v !== "") url.searchParams.set(k, v);
  });
  const res = await fetch(url.toString(), { method: "GET" });
  if (!res.ok) throw await res.json().catch(() => ({ error: "Request failed" }));
  return res.json();
}

async function apiPost(path, body) {
  const res = await fetch(API_BASE + path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw data;
  return data;
}

async function apiPut(path, body) {
  const res = await fetch(API_BASE + path, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw data;
  return data;
}

async function apiDelete(path) {
  const res = await fetch(API_BASE + path, { method: "DELETE" });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw data;
  return data;
}

/* ---------- Auth helpers (localStorage session) ---------- */

function saveUser(user) {
  localStorage.setItem("ems_user", JSON.stringify(user));
}
function currentUser() {
  try { return JSON.parse(localStorage.getItem("ems_user")); }
  catch { return null; }
}
function logout() {
  localStorage.removeItem("ems_user");
  window.location.href = "login.html";
}
function requireAuth() {
  if (!currentUser()) {
    window.location.href = "login.html";
    return false;
  }
  return true;
}

/* ---------- Toast ---------- */

function toast(msg, type = "info") {
  let wrap = document.querySelector(".toast-wrap");
  if (!wrap) {
    wrap = document.createElement("div");
    wrap.className = "toast-wrap";
    document.body.appendChild(wrap);
  }
  const icons = { success: "✓", error: "✕", warning: "!", info: "i" };
  const t = document.createElement("div");
  t.className = `toast ${type}`;
  t.innerHTML = `<span class="ic">${icons[type] || "i"}</span><span>${msg}</span>`;
  wrap.appendChild(t);
  setTimeout(() => { t.style.opacity = "0"; t.style.transform = "translateX(20px)"; setTimeout(() => t.remove(), 300); }, 3200);
}

/* ---------- Navbar rendering ---------- */

function renderNavbar(active = "") {
  const user = currentUser();
  const links = [
    { href: "index.html", label: "Home", key: "home" },
    { href: "events.html", label: "Events", key: "events" },
    { href: "booking_history.html", label: "My Bookings", key: "history" },
    { href: "organizer_dashboard.html", label: "Organizer", key: "organizer" },
    { href: "admin_dashboard.html", label: "Admin", key: "admin" },
  ];
  const linksHtml = links
    .map(l => `<li><a href="${l.href}" class="${active === l.key ? "active" : ""}" style="${active === l.key ? "color:var(--primary-600)" : ""}">${l.label}</a></li>`)
    .join("");

  const actions = user
    ? `<div class="nav-actions"><span style="color:var(--neutral-600);font-weight:500;font-size:0.9rem">Hi, ${user.full_name.split(" ")[0]}</span><button class="btn btn-ghost btn-sm" onclick="logout()">Logout</button></div>`
    : `<div class="nav-actions"><a href="login.html" class="btn btn-outline btn-sm">Login</a><a href="register.html" class="btn btn-primary btn-sm">Sign Up</a></div>`;

  return `
  <nav class="navbar" id="navbar">
    <div class="container nav-inner">
      <a href="index.html" class="nav-logo"><span class="logo-mark">E</span>EventHub</a>
      <ul class="nav-links" id="navLinks">${linksHtml}</ul>
      ${actions}
      <button class="nav-toggle" onclick="document.getElementById('navLinks').classList.toggle('open')">☰</button>
    </div>
  </nav>`;
}

function renderFooter() {
  return `
  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <div class="nav-logo" style="color:#fff;margin-bottom:1rem"><span class="logo-mark">E</span>EventHub</div>
          <p style="color:var(--neutral-400);max-width:320px">Your premier destination to discover events, book tickets, and experience unforgettable moments.</p>
        </div>
        <div>
          <h4>Explore</h4>
          <a href="events.html">All Events</a>
          <a href="events.html?category=Music Concert">Music</a>
          <a href="events.html?category=Conference">Conferences</a>
          <a href="events.html?category=Sports">Sports</a>
        </div>
        <div>
          <h4>Account</h4>
          <a href="login.html">Login</a>
          <a href="register.html">Register</a>
          <a href="booking_history.html">My Bookings</a>
          <a href="user_dashboard.html">Dashboard</a>
        </div>
        <div>
          <h4>Company</h4>
          <a href="#">About Us</a>
          <a href="#">Contact</a>
          <a href="#">Privacy Policy</a>
          <a href="#">Terms of Service</a>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 EventHub. All rights reserved.</span>
        <span>Built with Django REST + MongoDB Atlas</span>
      </div>
    </div>
  </footer>`;
}

/* ---------- Utilities ---------- */

function formatDate(d) {
  if (!d) return "";
  const dt = new Date(d + "T00:00:00");
  return dt.toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" });
}
function formatTime(t) {
  if (!t) return "";
  const [h, m] = t.split(":");
  const hr = parseInt(h);
  const ap = hr >= 12 ? "PM" : "AM";
  const hr12 = hr % 12 || 12;
  return `${hr12}:${m} ${ap}`;
}
function formatMoney(n) {
  return "₹" + Number(n || 0).toLocaleString("en-IN");
}
function getQuery(name) {
  return new URLSearchParams(window.location.search).get(name);
}
function escapeHtml(s) {
  return String(s || "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}
function placeholderImg(seed) {
  return `https://images.pexels.com/photos/1190297/pexels-photo-1190297.jpeg?auto=compress&cs=tinysrgb&w=800&dpr=1`;
}

/* ---------- Navbar scroll effect ---------- */
function initNavbarScroll() {
  const nav = document.getElementById("navbar");
  if (!nav) return;
  window.addEventListener("scroll", () => {
    nav.classList.toggle("scrolled", window.scrollY > 10);
  });
}

/* ---------- Mount common ---------- */
function mountCommon(activeNav) {
  const navEl = document.getElementById("nav-mount");
  if (navEl) navEl.innerHTML = renderNavbar(activeNav);
  const footEl = document.getElementById("footer-mount");
  if (footEl) footEl.innerHTML = renderFooter();
  initNavbarScroll();
}

/* ---------- QR Code generation (no library, SVG) ---------- */
function generateQrSvg(text, size = 160) {
  // Simple deterministic pseudo-QR pattern (visual representation)
  const grid = 21;
  let hash = 0;
  for (let i = 0; i < text.length; i++) hash = (hash * 31 + text.charCodeAt(i)) >>> 0;
  let cells = "";
  for (let y = 0; y < grid; y++) {
    for (let x = 0; x < grid; x++) {
      hash = (hash * 1103515245 + 12345) & 0x7fffffff;
      const on = (hash >> 8) % 100 < 48;
      // finder patterns corners
      const finder = (cx, cy) => x >= cx && x < cx + 7 && y >= cy && y < cy + 7 &&
        (x === cx || x === cx + 6 || y === cy || y === cy + 6 ||
         (x >= cx + 2 && x <= cx + 4 && y >= cy + 2 && y <= cy + 4));
      if (finder(0, 0) || finder(14, 0) || finder(0, 14) || on) {
        cells += `<rect x="${x * (size / grid)}" y="${y * (size / grid)}" width="${size / grid}" height="${size / grid}" fill="#0f172a"/>`;
      }
    }
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 ${size} ${size}" style="border-radius:8px;background:#fff;padding:8px"><rect width="${size}" height="${size}" fill="#fff"/>${cells}</svg>`;
}

/* expose for inline handlers */
window.apiGet = apiGet;
window.apiPost = apiPost;
window.apiPut = apiPut;
window.apiDelete = apiDelete;
window.currentUser = currentUser;
window.saveUser = saveUser;
window.logout = logout;
window.requireAuth = requireAuth;
window.toast = toast;
window.mountCommon = mountCommon;
window.formatDate = formatDate;
window.formatTime = formatTime;
window.formatMoney = formatMoney;
window.getQuery = getQuery;
window.escapeHtml = escapeHtml;
window.placeholderImg = placeholderImg;
window.generateQrSvg = generateQrSvg;
