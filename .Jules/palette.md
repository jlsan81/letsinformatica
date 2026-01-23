## 2026-01-23 - The "..." Alt Text Pattern
**Learning:** Detected a pattern of using "..." as placeholder alt text for informative images (product cards). This confuses screen reader users. Also identified "Em breve" links that were fully interactive, leading to dead ends.
**Action:** Audit legacy content for placeholder alt text. Ensure "Coming Soon" features use disabled states (`aria-disabled="true"`, `tabindex="-1"`) rather than dead links.
