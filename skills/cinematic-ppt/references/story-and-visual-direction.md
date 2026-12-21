# Story and visual direction

## Model the audience's change of mind

1. Write the audience's likely starting belief, your thesis, the decision or understanding they should leave with, and the evidence that can move them there.
2. Outline an arc that fits the subject. A useful starting sequence is recognizable situation → tension or surprising evidence → explanation → comparison or consequence → decision or callback. A research report can use question → method → result → limitations → next experiment. Adjust for audience and time.
3. Pitch two or three possible visual directions for a substantial creative deck, then choose the one with the clearest relationship to the subject. Judge the directions by legibility, narrative fit, asset availability, feasibility, and room for contrast. Carry a consistent visual motif forward and vary composition across scenes.

## Specify scene and beat before authoring

| Field | What to decide |
| --- | --- |
| Scene purpose | The new claim, question, or choice the audience should understand. State it in a sentence. |
| Opening frame | The focal object, headline, viewing angle, and what the audience can see before the first click. |
| Beat sequence | For each click, give the spoken cue, the exact visible change, and the reason for it. Preserve the focal object between beats when it helps orientation. |
| Evidence | Source link, measurement or comparison, units, assumptions and whether it is observed, estimated, or illustrative. Put the nuance in notes or an appendix if the slide needs space. |
| Handoff | The final state of this scene and the first state of the next. Choose a cut, fade, shared-object move, zoom, or another effect that supports the connection. |
| Fallback | A still frame, explicit labels, or successive editable slides that convey the same argument. |

If two elements move together and the viewer cannot tell which change matters, split the beat. Pause on the result so it can be read. Mix wide context, close detail, quantitative proof, and quiet section breaks. Use sound when it serves timing or meaning and the venue supports it. The meaning should survive muted playback. For charts, keep labels, units, axes and direct annotations readable, and choose the scale for the comparison the audience needs to make.

## Choose visual rules from the idea

| Idea | Visual treatment |
| --- | --- |
| Mechanism | Reveal inputs, transformation, outputs, and feedback in sequence. Move a marked sample through the stages. |
| Growth or bottleneck | Hold a known baseline and show a change in magnitude, elapsed time or queue length. Label the scale. |
| Tradeoff | Keep framing constant and vary the relevant parameter. Show the consequence in each state. |
| Hidden structure | Begin with the whole object. Zoom or crop to the component that explains the issue, then return to context. |
| Before and after | Keep the camera or diagram aligned and change only the properties being compared. |
| Human stakes | Return to a concrete person, task, or decision the audience recognized at the start. |

Start with one coherent font hierarchy, a small palette, and a clear grid or repeatable anchor points. Use image generation or sourced photography where it adds meaning, and request negative space for editable text. Use editable shapes and charts for quantities and mechanisms. Avoid duplicating the same composition when a shift in scale or viewpoint would tell the story better. Keep detailed explanations in speaker notes.

## Worked example — why a pipelined CPU stalls

**Audience and takeaway.** For an interview audience, explain why a load-use dependency can require a bubble even if forwarding exists. Illustrate a conventional five-stage pipeline and identify the timing assumptions in the notes.

1. **Establish normal flow.** Show five labeled stages with one instruction moving across them one cycle per click. Keep a cycle counter and use the same block geometry throughout.
2. **Introduce the conflicting pair.** Place a load and its dependent instruction in adjacent lanes. Reveal the dependent operand request while the load value is still unavailable. Give the value and its consumer the same accent color.
3. **Show the fix.** Keep the stage grid fixed. On the next beat hold the dependent instruction and introduce a clearly labeled bubble, then show the forwarding path once the value is ready. The stage grid makes the contrast visible even as static slides.
4. **Prove and close.** Show a checked timing table or actual trace if there is one. Reuse the original diagram and highlight the changed cycle. End with a concise rule tied to the illustrated implementation.

For a very different subject, use the same state-and-change method. A talk about reducing missed project handoffs could open on an unassigned task card, follow it through a process diagram, reveal where it waits, and end on the same card with a named owner and due time. The visual language comes from the work being explained.
