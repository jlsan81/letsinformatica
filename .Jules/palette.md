## 2024-05-22 - Improving "Coming Soon" States
**Learning:** Users find it frustrating when "Coming Soon" buttons look interactive but do nothing (or jump to the top of the page).
**Action:** Always apply `class="disabled"`, `tabindex="-1"`, and `aria-disabled="true"` to these links. This communicates the state to both sighted and screen reader users while preventing keyboard focus on non-functional elements.
