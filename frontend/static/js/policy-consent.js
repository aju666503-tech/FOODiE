(() => {
  const keys = ['privacy', 'terms'];
  const labels = { privacy: 'Privacy Policy', terms: 'Terms & Conditions' };
  const dialog = document.getElementById('policy-dialog');
  const frame = document.getElementById('policy-frame');
  const title = document.getElementById('policy-dialog-title');
  const close = document.getElementById('policy-dialog-close');
  const submit = document.getElementById('account-submit');
  const updateSubmit = () => { if (submit) submit.disabled = !keys.every(key => document.getElementById(`${key}-accepted`)?.checked); };
  keys.forEach(key => document.getElementById(`${key}-accepted`)?.addEventListener('change', updateSubmit));

  const enable = policy => {
    if (!keys.includes(policy)) return;
    const checkbox = document.getElementById(`${policy}-accepted`);
    const state = document.getElementById(`${policy}-review-state`);
    if (checkbox) checkbox.disabled = false;
    if (state) state.innerHTML = `I accept and agree to the <button type="button" class="policy-open-link" data-policy-url="${policy === 'terms' ? '/terms' : '/privacy'}" data-policy-title="${labels[policy]}">${policy === 'terms' ? 'Terms of Use' : 'Privacy Policy'}</button>. <b class="reviewed-label">Reviewed</b>`;
    updateSubmit();
  };
  const apply = values => (values || []).forEach(enable);

  document.addEventListener('click', event => {
    const button = event.target.closest('.policy-open-link');
    if (button) {
      if (!dialog || !frame) return;
      title.textContent = button.dataset.policyTitle || 'Review policy';
      frame.src = button.dataset.policyUrl;
      dialog.showModal();
      document.body.classList.add('policy-modal-open');
    }
  });
  const closeDialog = () => {
    if (dialog?.open) dialog.close();
    if (frame) frame.src = 'about:blank';
    document.body.classList.remove('policy-modal-open');
  };
  close?.addEventListener('click', closeDialog);
  dialog?.addEventListener('click', event => {
    if (event.target === dialog) closeDialog();
  });
  dialog?.addEventListener('close', () => document.body.classList.remove('policy-modal-open'));

  window.addEventListener('message', event => {
    if (event.origin !== location.origin || event.data?.type !== 'foodie-policy-reviewed') return;
    enable(event.data.policy);
    closeDialog();
  });
  async function refreshReviewStatus() {
    try {
      const response = await fetch('/policy-review-status', { credentials: 'same-origin', cache: 'no-store' });
      if (response.ok) apply((await response.json()).reviewed);
    } catch (_) { /* The form remains available; the review can be retried. */ }
  }
  refreshReviewStatus();
  updateSubmit();
})();
