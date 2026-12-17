# Skill flow

User's design goal and current knowledge -> short concept orientation -> dependency-ordered discussion list -> one concept or decision at a time -> recommend against the stated objective -> challenge weaker choices -> examine the user's reason or explicit override -> update decision record -> trace effects through dependent components -> revisit conflicts and unknowns -> explain the current system flow -> identify research questions -> resume or revise.

The discussion list tracks open, chosen, and revisit items. A challenged choice stays open until the user's reason addresses the objection or they explicitly choose the tradeoff. The record distinguishes a reasoned change in recommendation from a deliberate override. A revision records the previous and new choice. The effect trace connects that choice to interfaces, behavior, resources, timing, or other relevant constraints. An unsupported claim stays an estimate or open question until checked.

`save state` exports the goal, current outline, decisions, assumptions, open items, and next question. `resume from:` restores that conversation state and checks for stale assumptions. The final system flow describes component connections and event/data/control paths, including consequences of the selected parameters and remaining uncertainty.

The skill itself does not write project code. If the user later requests implementation, the agreed design becomes input to that separate task, subject to the target repository's instructions.

Skill feedback -> identify a reusable gap -> revise the relevant instruction and maintenance notes -> present the change for review -> publish only with authorization. Project-specific parameters remain in the design record.
