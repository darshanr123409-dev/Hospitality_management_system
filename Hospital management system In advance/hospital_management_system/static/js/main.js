/* ==========================================================
   HMS – Main JavaScript
   ========================================================== */

'use strict';

/* ── DOM Ready ── */
document.addEventListener('DOMContentLoaded', function () {
  initSidebarToggle();
  initActiveNavLinks();
  initTableSearch();
  initAutoDismissAlerts();
  initTooltips();
  initDropdowns();
});

/* =========================================================
   1. SIDEBAR TOGGLE (Mobile)
   ========================================================= */
function initSidebarToggle() {
  const sidebar = document.querySelector('.app-sidebar');
  const overlay = document.querySelector('.sidebar-overlay');
  const toggleBtns = document.querySelectorAll('.sidebar-toggle-btn, [data-sidebar-toggle]');

  if (!sidebar) return;

  function openSidebar() {
    sidebar.classList.add('open');
    if (overlay) {
      overlay.classList.add('active');
      overlay.style.display = 'block';
    }
    document.body.style.overflow = 'hidden';
  }

  function closeSidebar() {
    sidebar.classList.remove('open');
    if (overlay) {
      overlay.classList.remove('active');
      setTimeout(() => {
        if (!overlay.classList.contains('active')) {
          overlay.style.display = 'none';
        }
      }, 280);
    }
    document.body.style.overflow = '';
  }

  toggleBtns.forEach(btn => {
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      sidebar.classList.contains('open') ? closeSidebar() : openSidebar();
    });
  });

  if (overlay) {
    overlay.addEventListener('click', closeSidebar);
  }

  // Close sidebar on Escape key
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && sidebar.classList.contains('open')) {
      closeSidebar();
    }
  });

  // Close sidebar on resize above mobile breakpoint
  window.addEventListener('resize', function () {
    if (window.innerWidth >= 768 && sidebar.classList.contains('open')) {
      closeSidebar();
    }
  });
}

/* =========================================================
   2. ACTIVE NAV LINK HIGHLIGHTING
   ========================================================= */
function initActiveNavLinks() {
  const currentPath = window.location.pathname;

  // Dashboard sidebar links
  const sidebarLinks = document.querySelectorAll('.sidebar-nav a');
  sidebarLinks.forEach(link => {
    const href = link.getAttribute('href');
    if (!href || href === '#') return;

    // Exact match or starts-with match for sub-paths
    if (currentPath === href || (href !== '/' && currentPath.startsWith(href))) {
      link.classList.add('active', 'sidebar-active');

      // Remove active from other links
      sidebarLinks.forEach(other => {
        if (other !== link) {
          other.classList.remove('active', 'sidebar-active');
        }
      });
    }
  });

  // Public navbar links
  const navLinks = document.querySelectorAll('.site-header .nav-link');
  navLinks.forEach(link => {
    const href = link.getAttribute('href');
    if (!href || href === '#') return;

    if (currentPath === href || (href !== '/' && currentPath.startsWith(href))) {
      link.classList.add('active');
    }
  });
}

/* =========================================================
   3. TABLE SEARCH / FILTER
   ========================================================= */
function initTableSearch() {
  // Auto-wire all search inputs with data-table attribute
  const searchInputs = document.querySelectorAll('[data-table-search]');
  searchInputs.forEach(input => {
    const tableId = input.getAttribute('data-table-search');
    const table = document.getElementById(tableId);
    if (!table) return;

    input.addEventListener('input', function () {
      filterTable(table, this.value.trim().toLowerCase());
    });
  });

  // Also wire generic .table-search inputs to closest table
  const genericSearchInputs = document.querySelectorAll('.table-search');
  genericSearchInputs.forEach(input => {
    if (input.hasAttribute('data-table-search')) return; // already handled

    const card = input.closest('.data-card');
    const table = card ? card.querySelector('table') : null;
    if (!table) return;

    input.addEventListener('input', function () {
      filterTable(table, this.value.trim().toLowerCase());
    });
  });
}

/**
 * Filters visible rows in a table based on a query string.
 * @param {HTMLTableElement} table
 * @param {string} query
 */
function filterTable(table, query) {
  const tbody = table.querySelector('tbody');
  if (!tbody) return;

  const rows = tbody.querySelectorAll('tr');
  let visibleCount = 0;

  rows.forEach(row => {
    const text = row.textContent.toLowerCase();
    const matches = text.includes(query);
    row.style.display = matches ? '' : 'none';
    if (matches) visibleCount++;
  });

  // Show/hide "no results" row
  let noResultsRow = tbody.querySelector('.no-results-row');
  if (visibleCount === 0 && query !== '') {
    if (!noResultsRow) {
      const colspan = table.querySelectorAll('thead th').length || 5;
      noResultsRow = document.createElement('tr');
      noResultsRow.className = 'no-results-row';
      noResultsRow.innerHTML = `
        <td colspan="${colspan}" class="text-center py-4 text-muted">
          <i class="bi bi-search me-2"></i>No results found for "<strong>${escapeHtml(query)}</strong>"
        </td>`;
      tbody.appendChild(noResultsRow);
    } else {
      noResultsRow.style.display = '';
      const strong = noResultsRow.querySelector('strong');
      if (strong) strong.textContent = query;
    }
  } else if (noResultsRow) {
    noResultsRow.style.display = 'none';
  }
}

/** Escapes HTML special characters to prevent XSS in dynamic content. */
function escapeHtml(str) {
  const div = document.createElement('div');
  div.textContent = str;
  return div.innerHTML;
}

/* =========================================================
   4. AUTO-DISMISS ALERTS
   ========================================================= */
function initAutoDismissAlerts() {
  const AUTO_DISMISS_DELAY = 4000; // ms

  const alerts = document.querySelectorAll('.alert[data-auto-dismiss], .alert.auto-dismiss');
  alerts.forEach(alert => {
    const delay = parseInt(alert.getAttribute('data-auto-dismiss')) || AUTO_DISMISS_DELAY;
    setTimeout(() => dismissAlert(alert), delay);
  });

  // Also auto-dismiss Django messages styled as Bootstrap alerts
  const djangoMessages = document.querySelectorAll('.django-messages .alert, .messages-container .alert');
  djangoMessages.forEach(alert => {
    setTimeout(() => dismissAlert(alert), AUTO_DISMISS_DELAY);
  });
}

function dismissAlert(alertEl) {
  if (!alertEl || !document.body.contains(alertEl)) return;

  alertEl.style.transition = 'opacity 0.4s ease, max-height 0.4s ease, margin 0.4s ease, padding 0.4s ease';
  alertEl.style.opacity = '0';
  alertEl.style.maxHeight = alertEl.offsetHeight + 'px';

  requestAnimationFrame(() => {
    alertEl.style.maxHeight = '0';
    alertEl.style.marginTop = '0';
    alertEl.style.marginBottom = '0';
    alertEl.style.paddingTop = '0';
    alertEl.style.paddingBottom = '0';
    alertEl.style.overflow = 'hidden';
  });

  setTimeout(() => alertEl.remove(), 450);
}

/* =========================================================
   5. TOOLTIPS
   ========================================================= */
function initTooltips() {
  if (typeof bootstrap === 'undefined' || !bootstrap.Tooltip) return;

  const tooltipEls = document.querySelectorAll('[data-bs-toggle="tooltip"]');
  tooltipEls.forEach(el => {
    new bootstrap.Tooltip(el, {
      trigger: 'hover focus',
      placement: el.getAttribute('data-bs-placement') || 'top',
    });
  });
}

/* =========================================================
   6. DROPDOWNS (extra init if needed)
   ========================================================= */
function initDropdowns() {
  if (typeof bootstrap === 'undefined' || !bootstrap.Dropdown) return;

  const dropdownEls = document.querySelectorAll('[data-bs-toggle="dropdown"]');
  dropdownEls.forEach(el => {
    if (!bootstrap.Dropdown.getInstance(el)) {
      new bootstrap.Dropdown(el);
    }
  });
}

/* =========================================================
   7. UTILITY EXPORTS (global helpers)
   ========================================================= */

/**
 * Shows a temporary toast-style alert at the top of the page.
 * @param {string} message
 * @param {'success'|'danger'|'warning'|'info'} type
 */
window.hmsShowAlert = function (message, type = 'success') {
  const container = document.querySelector('.django-messages, .messages-container')
    || createMessagesContainer();

  const iconMap = {
    success: 'bi-check-circle-fill',
    danger:  'bi-exclamation-circle-fill',
    warning: 'bi-exclamation-triangle-fill',
    info:    'bi-info-circle-fill',
  };

  const alert = document.createElement('div');
  alert.className = `alert alert-${type} alert-dismissible fade show auto-dismiss d-flex align-items-center gap-2`;
  alert.innerHTML = `
    <i class="bi ${iconMap[type] || 'bi-info-circle-fill'}"></i>
    <span>${escapeHtml(message)}</span>
    <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>`;
  container.appendChild(alert);

  setTimeout(() => dismissAlert(alert), 4000);
};

function createMessagesContainer() {
  const div = document.createElement('div');
  div.className = 'messages-container position-fixed top-0 end-0 p-3';
  div.style.cssText = 'z-index:9999; max-width:400px;';
  document.body.appendChild(div);
  return div;
}

/**
 * Confirms a destructive action (e.g., delete).
 * @param {string} message
 * @returns {boolean}
 */
window.hmsConfirm = function (message = 'Are you sure you want to perform this action?') {
  return window.confirm(message);
};