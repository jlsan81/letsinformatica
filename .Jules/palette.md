## 2024-05-22 - Handling "Coming Soon" States in Dashboard Cards
**Learning:** Users often click "Coming Soon" buttons expecting a modal or newsletter signup if they look interactive. Leaving them as active links (`href="#"`) creates frustration.
**Action:** Always use `.disabled` class combined with `aria-disabled="true"` and `tabindex="-1"` for these placeholders to clearly communicate non-interactivity while preserving the layout structure.
