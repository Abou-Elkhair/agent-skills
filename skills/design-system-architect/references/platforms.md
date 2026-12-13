# Platform behavior and motion

Keep the task, content and semantic roles consistent. Allow navigation, controls, gestures, typography and transitions to differ.

| Target | Design decision | Exercise |
| --- | --- | --- |
| Web | Prefer semantic HTML, logical CSS, visible focus and pointer-independent actions. Use rem for scalable text and content-driven breakpoints. | Complete by keyboard, zoom text to 200%, test reflow at 320 CSS px including sticky regions. Handle genuinely two-dimensional tables separately. |
| Android | Follow [Material 3 adaptive guidance](https://developer.android.com/develop/ui/compose/layouts/adaptive). Use dp for layout and sp for text. Aim for 48 dp touch areas. | Change window size while editing. Preserve selection across bar/rail and list/detail changes. Test system back, IME and TalkBack. |
| iOS | Follow [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/). Use system controls, Dynamic Type, safe areas and points. Aim for 44 pt touch areas. | Test VoiceOver, larger accessibility sizes, sheet dismissal with unsaved edits and back navigation. |

For React Native and Flutter branch on host behavior where appropriate. Validate on each native target. A responsive web preview only verifies web.

## Arabic and English

Mirror reading order, logical alignment, hierarchy and directional arrows. Preserve logos, playback symbols and meaningful data direction. Isolate unknown injected strings with bdi or platform bidirectional isolation. Keep phone, code and account runs intact. Format dates, digits and currency by requested locale. Never concatenate translated sentence fragments.

Test “مراجعة الطلب INV-2048 بقيمة ١٢٬٥٠٠٫٠٠ ر.س.” alongside “Review request INV-2048”. Verify copy/paste, punctuation, truncation, icon placement, scrolling, focus traversal and screen-reader order. Include long Arabic labels and diacritics.

## Motion contract

Record trigger, start/end state, animated properties, timing curve or spring, interruption, input blocking, focus and reduced-motion outcome. Follow [Apple motion guidance](https://developer.apple.com/design/human-interface-guidelines/motion) on iOS and native transitions on Android. Haptics supplement visible feedback. Respect system preferences.

Example web drawer opening — save the invoking control, make background inert and move focus to the heading. Translate from logical end by 12px to zero with opacity 0→1 over 180ms ease-out. On close reverse from the current frame over up to 120ms. Cancel obsolete callbacks when reopened. Restore focus on completed dismissal, with a stable fallback if the trigger vanished. Under reduced motion switch immediately and preserve all focus and status behavior. These timings are prototype defaults. Test rapid reversal and slow content.
