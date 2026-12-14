# Architecture playbook

Use [GOV.UK journey mapping](https://www.gov.uk/service-manual/user-research/creating-an-experience-map) to separate the existing experience from a proposed flow. Use [WAI navigation menus](https://www.w3.org/WAI/tutorials/menus/) for orientation and consistent navigation.

## Three complementary maps

A sitemap answers where to go. A task flow describes a user's progress. A transition table describes what the system may change. Keep stable node IDs across maps. A dialog can be a task step without becoming a top-level destination. Avoid one page per status when filters are sufficient.

For an object with several owners, consider a canonical detail page with role-specific actions. Compare this with separate task queues. Record how a saved URL behaves when the user's permission changes. On return restore filters, sort, page and focus when still valid. If the item disappeared after an action, explain why and focus a stable neighbor.

## Example flow for an approved return policy

```mermaid
flowchart TD
 Q["Review queue"] --> D["Inspect revision"]
 D --> G{"Can return this version?"}
 G -->|No| V["View current status"]
 G -->|Yes| C["Enter reason"]
 C --> K{"Reason valid?"}
 K -->|No| C
 K -->|Yes| P["Submit once"]
 P -->|Confirmed| A["Author sees reason"]
 P -->|Outcome unknown| S["Check status"]
 P -->|Conflict| V
 S -->|Confirmed| A
 S -->|Still unknown| H["Keep pending and offer support"]
```

The reviewer and author see different views of the same version. A failed network response does not prove failure of the action. Preserve the draft and reconcile status before offering another submission. Verify actual retry and support policy.

## Validate the IA

Write a task that avoids the destination label. Example “Find out why your submission came back last week.” Record first destination, path, backtracking and success criteria. For Arabic and English, test labels independently and keep object IDs identical. List untested assumptions and conflicting vocabulary for later validation.

## Framework

Use [Jesse James Garrett, The Elements of User Experience](https://www.peachpit.com/content/images/9780321683687/samplepages/0321683684.pdf), chapter 5, as the conceptual foundation. The deliverables and validation conventions here are project practices.
