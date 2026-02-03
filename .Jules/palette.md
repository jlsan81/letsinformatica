## 2024-10-24 - Disabled Links Accessibility
**Learning:** Adding only `.disabled` class to an anchor (`<a>`) tag visualy disables it but leaves it keyboard accessible and clickable. Bootstrap requires `aria-disabled="true"` and `tabindex="-1"` to truly disable the interaction for all users.
**Action:** Always verify `tabindex` and `aria` attributes when "disabling" links that act as buttons.
