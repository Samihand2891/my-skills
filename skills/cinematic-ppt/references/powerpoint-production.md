# PowerPoint production and verification

## Select an authoring route

- Use a presentation authoring tool that writes or exports PPTX, or generate the file with an available library such as PptxGenJS or python-pptx. Inspect the chosen tool's supported operations before promising transitions, notes, embedded media, or accessibility fields. Save notes and structure with the deck.
- Prefer the audience's actual display ratio or brand template. Use 16:9 when unspecified. Keep text and charts editable, use native objects for diagrams that users need to change, and use original imagery or rendered scenes where the subject calls for them.
- Lay out using deliberate typography, a predictable margin, alignment guides, and a strong focal point. Use speaker notes for narration, beat cues, source details, and likely questions. Add a title and logical reading order, descriptive alt text where the authoring tool supports it, and redundant labeling for information encoded by color.

[PptxGenJS documentation](https://gitbrent.github.io/PptxGenJS/docs/introduction/) · [python-pptx notes](https://python-pptx.readthedocs.io/en/develop/user/notes.html) · [PowerPoint accessibility guidance](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities)

## Translate a beat into a deliverable

| Desired effect | Implementation | Fallback |
| --- | --- | --- |
| Reveal one statement, label, or arrow | Use an on-click native entrance or emphasis effect, in the intended order. | Duplicate the slide and add or highlight the element on the next copy. Keep all shared objects fixed. |
| Track an object through a process, change scale, or shift viewpoint | Duplicate the slide, keep the meaningful object, move or resize it in the second state, and apply Morph to the second slide when the available authoring route supports it. Preview the object match in PowerPoint. | Use two or three clean static states with the same anchor object and a visible label for the change. |
| Compare two outcomes | Use identical compositions, scales, labels, and units. Toggle by click or reveal side by side. | Show both states side by side. Explain the assumptions in speaker notes. |
| Communicate continuous 3D, simulation, or complex camera motion | Render a short original clip, embed an MP4 with H.264 video and AAC audio if present, and select an informative poster frame. Verify the file in the planned playback environment. | Use the poster and a small sequence of keyframes or a legible diagram. Keep the result and its context visible. |
| Let the viewer drive an interactive simulation | Supply a browser companion if this interaction is requested. Build just the interaction the talk needs, and keep presenter navigation straightforward. | Include the key scenarios in the main PPTX with a summary and matching labels. |

When using duplicates for builds, preserve the intended click order and include only meaningful final states in any requested PDF or handout when appropriate. Use cuts or fades between ordinary slides, one motivated signature transition at each important handoff, and time for the audience to read the result. Review transitions with the notes. PowerPoint features and playback vary by version and viewer, including how media plays and how animation exports.

[Animations and transitions](https://support.microsoft.com/en-us/powerpoint/the-difference-between-animations-and-transitions) · [Use Morph](https://support.microsoft.com/en-gb/powerpoint/training/use-the-morph-transition-in-powerpoint?nochrome=true) · [Embed video](https://support.microsoft.com/en-gb/powerpoint/insert-and-play-a-video-file-from-your-computer)

## Review the exported deck

1. **Story pass.** Read only the slide headlines and look at the thumbnails. Check whether the argument remains understandable, the hero scenes earn their time, and the ending gives the audience an answer or next action.
2. **Evidence pass.** Check figures against sources. Confirm units, time window, denominators, labels, and distinction between evidence and illustration. Keep source URLs and credit for external assets in notes or an appendix.
3. **Visual pass.** Render the actual PPTX to images or PDF when possible. Inspect the full deck as a contact sheet and zoom into important slides. Fix clipping, bad padding, garbled characters, poor contrast, stretched images, and small labels. Confirm the intended information stays visible when slides are read without narration.
4. **Playback pass.** Rehearse in the target viewer when available. Check click order, transitions, video start and ending frames, offline media, notes, and the run of scenes at actual talk speed. A static render confirms appearance at rest. Playback verification requires playing the file.
5. **Hand over.** Provide the editable PPTX. Include PDF, video, or HTML only as requested or as needed for an agreed feature. State which effects were implemented and which could be previewed. If motion support is unavailable, deliver the best static beat sequence and explain the substitution.
