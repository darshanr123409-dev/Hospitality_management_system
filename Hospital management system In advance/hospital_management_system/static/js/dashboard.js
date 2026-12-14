/* Dashboard-only interactions. */
(function () {
	'use strict';

	document.addEventListener('DOMContentLoaded', function () {
		const sidebarToggle = document.getElementById('sidebarToggle');
		const sidebar = document.querySelector('.app-sidebar');
		if (sidebarToggle && sidebar) {
			sidebarToggle.addEventListener('click', function () {
				sidebar.classList.toggle('open');
			});
		}

		document.querySelectorAll('[data-confirm]').forEach(function (form) {
			form.addEventListener('submit', function (event) {
				if (!window.confirm(form.dataset.confirm)) {
					event.preventDefault();
				}
			});
		});
	});
}());
