(() => {
  const KEY = 'jeanPaulParfumsCart';
  const money = value => new Intl.NumberFormat('es-CO', {style:'currency', currency:'COP', maximumFractionDigits:0}).format(Number(value || 0));
  const readCart = () => {
    try { return JSON.parse(localStorage.getItem(KEY) || '[]'); } catch (_) { return []; }
  };
  const saveCart = cart => {
    localStorage.setItem(KEY, JSON.stringify(cart));
    updateBadges(cart);
    renderCart(cart);
  };
  const updateBadges = cart => {
    const count = cart.reduce((sum, item) => sum + Number(item.quantity || 0), 0);
    document.querySelectorAll('[data-cart-count]').forEach(el => el.textContent = count);
  };
  const renderCart = cart => {
    const container = document.getElementById('cart-items');
    if (!container) return;
    const count = cart.reduce((sum, item) => sum + item.quantity, 0);
    const total = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
    document.getElementById('item-count').textContent = `${count} ${count === 1 ? 'artículo' : 'artículos'}`;
    document.getElementById('cart-total').textContent = money(total);
    if (!cart.length) {
      container.innerHTML = '<div class="cart-empty">Todavía no has agregado productos a tu pedido.</div>';
      return;
    }
    container.innerHTML = cart.map(item => `
      <article class="cart-line">
        <div class="cart-line-info"><strong>${escapeHtml(item.name)}</strong><small>${escapeHtml(item.variant)}</small><b>${money(item.price)}</b></div>
        <div class="cart-line-actions">
          <button type="button" data-action="minus" data-id="${item.id}" aria-label="Restar">−</button>
          <span>${item.quantity}</span>
          <button type="button" data-action="plus" data-id="${item.id}" aria-label="Sumar">＋</button>
          <button type="button" class="remove-item" data-action="remove" data-id="${item.id}">Quitar</button>
        </div>
      </article>`).join('');
  };
  const escapeHtml = value => String(value).replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
  document.addEventListener('click', event => {
    const add = event.target.closest('.add-to-cart');
    if (add) {
      const variantId = add.dataset.variantId;
      if (!variantId) return;
      const item = {
        id: `${add.dataset.perfumeId}-${variantId}`,
        perfumeId: add.dataset.perfumeId,
        variantId,
        name: add.dataset.perfume,
        variant: add.dataset.variantLabel,
        price: Number(add.dataset.price || 0),
        quantity: 1
      };
      const cart = readCart();
      const existing = cart.find(row => row.id === item.id);
      if (existing) existing.quantity += 1; else cart.push(item);
      saveCart(cart);
      const original = add.innerHTML;
      add.innerHTML = 'Agregado al pedido ✓';
      setTimeout(() => { add.innerHTML = original; }, 1300);
      return;
    }
    const action = event.target.closest('[data-action]');
    if (action) {
      const cart = readCart();
      const item = cart.find(row => row.id === action.dataset.id);
      if (action.dataset.action === 'remove') saveCart(cart.filter(row => row.id !== action.dataset.id));
      else if (item) {
        item.quantity += action.dataset.action === 'plus' ? 1 : -1;
        saveCart(cart.filter(row => row.quantity > 0));
      }
    }
  });
  const delivery = document.getElementById('delivery-type');
  if (delivery) delivery.addEventListener('change', () => {
    document.getElementById('address-wrap').hidden = delivery.value !== 'Domicilio';
    document.getElementById('customer-address').required = delivery.value === 'Domicilio';
  });
  const form = document.getElementById('checkout-form');
  if (form) form.addEventListener('submit', event => {
    event.preventDefault();
    const cart = readCart();
    if (!cart.length) { alert('Agrega al menos un producto antes de enviar el pedido.'); return; }
    const number = document.querySelector('[data-whatsapp-number]').dataset.whatsappNumber;
    if (!number) { alert('La tienda todavía no ha configurado su número de WhatsApp.'); return; }
    const data = new FormData(form);
    const total = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
    const lines = cart.map(item => `• ${item.name} — ${item.variant}\n  Cantidad: ${item.quantity} x ${money(item.price)} = ${money(item.price * item.quantity)}`);
    const message = [
      '¡Hola! Quiero realizar el siguiente pedido:',
      '',
      ...lines,
      '',
      `TOTAL ESTIMADO: ${money(total)}`,
      '',
      `Nombre: ${data.get('name')}`,
      `Contacto: ${data.get('phone')}`,
      `Entrega: ${data.get('delivery')}`,
      data.get('delivery') === 'Domicilio' ? `Dirección: ${data.get('address')}` : '',
      data.get('notes') ? `Observaciones: ${data.get('notes')}` : '',
      '',
      'Quedo atento/a a la confirmación de disponibilidad y medios de pago.'
    ].filter(Boolean).join('\n');
    window.location.href = `https://wa.me/${number}?text=${encodeURIComponent(message)}`;
  });
  const cart = readCart();
  updateBadges(cart);
  renderCart(cart);
})();
