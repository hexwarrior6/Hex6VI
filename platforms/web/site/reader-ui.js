import { mount, icon } from '../components/cut-frost/index.js';

export function mountControls(scope) {
  for (const input of scope.querySelectorAll('.hex6-field, .hex6-range, .hex6-check')) {
    const label = input.closest('label');
    if (input.type === 'checkbox') {
      label.classList.add('check');
    } else {
      const wrapper = document.createElement('span');
      wrapper.className = input.matches('select') ? 'pick' : input.type === 'range' ? 'rail' : 'field';
      if (input.matches('select') && !input.hasAttribute('aria-label')) input.setAttribute('aria-label', label.firstChild.textContent.trim());
      input.before(wrapper);
      wrapper.append(input);
    }
    input.classList.remove('hex6-field', 'hex6-range', 'hex6-check');
  }
  return mount(scope);
}

export function mountReader() {
  const header = document.querySelector('.toolbar');
  const messages = mount(header);
  const print = document.querySelector('#print-book');
  print.insertAdjacentHTML('beforeend', icon('up'));
  for (const controls of document.querySelectorAll('.watermark-controls,.cn-controls,.latin-controls')) mountControls(controls);
  return (message, tone) => messages.toast(message, tone === 'error');
}
