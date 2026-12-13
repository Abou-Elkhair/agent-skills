# Core inventory

Maintain a coverage matrix with one row per applicable component and one column per target. Track proposed, approved, designed, coded and verified separately. Mark native substitutions and unsupported cases explicitly. Reuse the template for each family. Include the complete core in a new system, then add domain components justified by tasks.

| Family | Core | Test at minimum |
| --- | --- | --- |
| Actions | Button, icon button, link, menu button | accessible name, busy state, rapid activation |
| Inputs | Text field, password, search, textarea, select, date picker | IME, paste, validation, clear, disabled and read-only |
| Selection | Checkbox, radio group, switch, segmented control, chip | group label, mixed state where valid, keyboard |
| Navigation | App bar, primary navigation, tabs, breadcrumbs, pagination | current destination, history, restored selection |
| Disclosure | Accordion, dialog, sheet/drawer, menu, popover, tooltip | dismissal, focus return, long content |
| Feedback | Inline error, alert, toast, progress, skeleton | queued announcements, retry, timeout and persistence |
| Display | Icon, avatar, badge, card, list, divider, table | missing data, overflow, sorting, alternate labels |
| Patterns | Form, search/filter, confirmation, loading, empty, offline, denied, failure | preserve input and scroll, distinguish no records from no matches |

Treat data grids, bulk selection, date ranges, file upload, OTP, charts, trees, maps and financial input as extensions. Document dependency and why core composition falls short. For charts provide equivalent values and accessible labels. For a grid define editing, focus and virtualization behavior before implementation.

## Example — save changes

Use a semantic button with optional leading icon and text. Separate intent, emphasis, size and content. Drive hover, focus, press and busy from runtime state. Disable incompatible combinations such as icon-only with no accessible label.

| Event | Outcome | Verification |
| --- | --- | --- |
| Activate valid form | Request once, preserve width, announce saving | Rapid Enter and click submit once |
| Failure | Restore ability to retry, retain values and show error near action | Keyboard can retry without retyping |
| Success | Announce saved and reflect confirmed values | A stale response cannot overwrite a newer edit |
| Cancel before submit | Return to prior view | No write occurs |

Focus can coexist with busy. Preserve a reachable focus target while preventing repeat activation. Use a visible label like “حفظ التغييرات” / “Save changes”. Forbid silent icon substitution when the label wraps.
