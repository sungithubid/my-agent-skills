# Diagnostic prompts

Use these as investigation leads. A finding needs a task consequence and evidence; a matching color, font, or component is insufficient.

| Pattern | Ask | Possible response | Legitimate reason to keep |
| --- | --- | --- | --- |
| Decorative section labels | Does the label distinguish otherwise ambiguous sections? | Remove duplicate taxonomy. | Step position, category, or an identifier the user needs. |
| Implementation-heavy copy | Does this fact change a user's decision? | Translate it into a relevant capability. | Verified privacy, compatibility, or troubleshooting context. |
| Status ornament | Where does this state originate and when does it change? | Bind it to actual state; expose unavailable or stale data. | Connection health or freshness required for a decision. |
| Default visual palette | Does it fit the established product identity? | Reuse brand tokens or select a reasoned palette. | Deliberate expressive identity with adequate readability. |
| Excess containers | Do boundaries reveal relationships? | Flatten redundant grouping and clarify priority. | Independent selectable items or distinct task groups. |
| Repeated decorative icons | Does the symbol improve recognition? | Remove repetition; keep consistent meaningful symbols. | Scanning, learned navigation, or audience-appropriate expression. |
| Inflated interface copy | Can the user tell what will happen next? | Name the action, object, and necessary consequence. | Useful brand voice that leaves the action clear. |
| Mechanical counter-style | Was another template substituted without a reason? | Return to audience, task, and existing design context. | An editorial or playful style intentionally chosen for this product. |

## Turn a clue into a supported finding

1. Locate the element: route and selector, component and line, or screenshot region.
2. Describe the observation without guessing implementation.
3. Connect it to a task consequence.
4. Check competing explanations, including design-system and brand requirements.
5. Recommend a minimal change or a targeted verification step.

**Supported:** `src/Overview.tsx:18` renders a constant connected label while `useFeed` exposes connection errors. The operator cannot distinguish a stopped feed from a healthy one. Show the actual connection state and last update time; exercise disconnect and recovery.

**Unsupported:** “This dashboard has green pills, so its telemetry is fake.” A screenshot cannot establish the data source.

## Decision order

Resolve task blockers and misleading information before decorative preferences. Then consider hierarchy, interaction cost, clear copy, consistency, accessibility, responsive behavior, and visual noise. These dimensions interact; no fixed weighting applies to every product.

Accessibility and truthful state communication are not aesthetic tradeoffs. Retain necessary error messages, instructions, status distinctions, and control names while simplifying the presentation.
