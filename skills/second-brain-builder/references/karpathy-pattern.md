# Karpathy's LLM Wiki pattern

Primary source: [Andrej Karpathy, LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). Read the current source when its exact wording or updates matter. It is an idea file, not a fixed implementation specification.

## Three layers

1. **Raw sources:** user-curated originals; the agent reads them and does not rewrite them.
2. **Wiki:** persistent, interlinked Markdown pages that the agent incrementally maintains. Additions revise existing concept/entity/synthesis pages and surface contradictions instead of leaving every question to reassemble isolated chunks.
3. **Schema:** project instructions that define structure and operations. Co-evolve them with the user as the real workflow becomes clear.

## Operations

- **Ingest:** process an approved source, discuss its meaning, create or revise relevant pages and cross-references, and record the change.
- **Query:** navigate an index and wiki, inspect underlying sources for precision, answer with citations, and optionally file useful new synthesis back.
- **Lint:** check contradictions, staleness, missing connections, orphans and evidence gaps.
- **Index and log:** keep a content catalog and a chronological change record. They solve different retrieval problems.

The user curates sources and directs interpretation; the agent does the filing and maintenance. Start with Markdown links and file search. Obsidian, Git, clips, images, plugins, local search engines, charts and slide formats are optional implementation choices. Karpathy does not prescribe the supplied setup document's folder names, GitHub visibility, testing protocol or approval points.
