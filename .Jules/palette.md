## 2024-05-22 - Handling "Coming Soon" Links
**Learning:** Found links used for "Coming Soon" features with `href="#"`. This confuses screen reader users and keyboard navigators who expect an action.
**Action:** Apply `.disabled` class (if using Bootstrap), `aria-disabled="true"`, and `tabindex="-1"` to semantic `<a>` tags to properly communicate unavailability while preserving layout.

## 2024-05-22 - Decorative Card Images
**Learning:** Placeholder or illustrative images in cards often have `alt="..."` or generic text, creating noise.
**Action:** When the card title fully describes the content, set image `alt=""` to mark it as decorative, reducing cognitive load for screen reader users.
