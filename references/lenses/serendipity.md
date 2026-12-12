# Lens: serendipity (predictable vs. discoverable)

**The question:** does the product ever show users something they didn't ask for that turns out to matter to them? Or do they only ever see what they already know, find what they already searched for, and get what the algorithm already decided they want?

Serendipity is not randomness. It is the engineered chance of meeting something you didn't know you wanted, wouldn't have searched for, and are glad you found.

**This lens is opt-in.** A regular `audit` doesn't run it. It's for products with something to discover: content, items, records with rich connections, or other users. Its findings are **opportunities** rather than broken workflows, so they're held to a higher bar: every one must trace to a real surface, data model or flow, and to a concrete benefit over pure relevance or recency.

## When serendipity is wrong
Don't suggest it where focus and precision are clearly right:
- High-intent, transactional or safety-critical flows (checkout, payments, medical, legal, an incident in progress, form submission, deadline work).
- Tools whose users want exact retrieval: accounting, ops consoles, developer tools, admin panels. An empty state or a post-action moment may still deserve one quiet suggestion; nothing more.
- Any surface where an unexpected item could cost the user time, money or trust.

If most of the product is like this, the right output is a short inventory and "serendipity opportunity: low overall", not a list of features.

## Ethics guard
- **No engagement bait:** suggestions serve the user's interests, not time-on-site. No infinite-scroll hooks, variable-reward tricks, guilt or FOMO.
- **Privacy:** ambient or social signals ("12 people are exploring this") use aggregates with minimum thresholds and never reveal an individual's activity without their consent. "People like you" mechanisms must not let one user infer another's private behavior. Matching people requires opt-in on both sides.
- **Control:** every serendipitous surface can be dismissed, muted or turned off, and is labeled as a suggestion.
- Any finding that needs one of these safeguards names it in its acceptance criteria.

## Dimensions (`category` values), probes and signals

### `discovery-architecture`: discovery architecture
- Is the product search-only? Is there a browse or explore mode for users who arrive without a goal?
- Does search return only literal matches, or does it expand to related terms, shared tags, similar items or behavioral co-occurrence?
- Do categories, tags or sections ever connect to each other, or are they silos?
- Do all ranked surfaces favor popular or recent items, so good, under-exposed content stays buried (a rich-get-richer effect)?
- Signals: `explore`, `browse`, `discover` routes; `related`, `similar`, `more_like_this`, embeddings and vector search (`pgvector`, `faiss`, `pinecone`), tag graphs; `ORDER BY created_at`/`popularity`/`views_count` as the only orderings.

### `transitional`: contextual and transitional serendipity
- Empty states (zero results, empty collections, first use): do they only announce absence, or offer an alternative starting point?
- End of content (last page, finished article, exhausted feed): is there a "what's next" that can reach outside the current context?
- Success, completion and confirmation screens: confirmation only, or one well-chosen, relevant suggestion?
- Loading or transition moments where attention is briefly free.
- Signals: `EmptyState` components, "No results" strings, success or confirmation templates, end-of-list handling.

### `filter-bubble`: personalization without the filter bubble
- Recommendations: is there any diversity or exploration term (MMR, epsilon-greedy, category quotas), or do they converge on what the user already likes?
- Is there an "outside your usual" surface?
- Collaborative signals: do overlapping users' discoveries reach each other ("people who engage with what you do also found…")?
- Temporal: does older but still relevant content ever resurface ("you might have missed this")?
- Signals: recommender code (`recommend`, `collaborative`, `implicit`, `lightfm`, `surprise`), scoring functions, `diversity`, `explore_rate`, `epsilon`.

### `ambient-social`: social and ambient serendipity
- Does each user work in total isolation? Is there a quiet, aggregate signal of what others find valuable now?
- In multi-user products, could users with non-obvious shared interests or complementary skills be introduced (opt-in)?
- Is user-generated work (annotations, contributions, creations) visible only to its author, when others would benefit from finding it?
- Signals: `visibility`/`public` flags on user content, activity tables, follower graphs, profile fields with interests or skills.

### `content-serendipity`: content and item serendipity
- Curated or featured sections: entirely predictable, or is there a deliberate wildcard slot?
- Long-tail content that never gets ranked anywhere: is there a time-boxed exposure window with measurement?
- Date-associated content or records with no "on this day", anniversary or seasonal surfacing.
- Multiple sections or tools that never surface each other's content when the connection is strong.
- Signals: `featured`, `editor_pick`, `curated` flags; date fields on content (`published_on`, `event_date`); per-section models with shared tags or entities.

### `interaction`: interface and interaction serendipity
- Is there a "surprise me" or random entry point for users who would welcome handing over control?
- Feeds and lists: strictly chronological or relevance order, with no varied or promoted items?
- Reading and viewing surfaces: is there a contextual tangent ("while you're here…") that's an aside, not an ad?
- Navigation: only hierarchical and intent-driven, or is there lateral, "adjacent to here" movement?
- Signals: `random`, `ORDER BY RANDOM()`/`?` sample endpoints, feed builders, sidebar or related-content components, breadcrumb-only navigation.

### `discovery-measurement`: measurement and serendipity infrastructure
Only when serendipitous surfaces exist or are being proposed together:
- Is discovery source instrumented (search vs. direct vs. serendipitous surface), so the product knows whether surprise works or is just noise?
- Can users signal whether an unexpected suggestion was welcome (feedback loop)?
- Is there a curation layer for the serendipity pool: a quality floor, freshness, editorial review?
- Signals: analytics events with a `source`/`via`/`referrer` property, feedback endpoints (`not_interested`, `hide`, thumbs), curation admin screens.

## Don't flag
- Anything in "When serendipity is wrong".
- Suggestions for capabilities the product doesn't have (a recommendation engine in a product with three content items). Suggest only what the existing data and surfaces support; say honestly when it needs new computation or infrastructure.
- Variations of one underlying gap. File the core gap once with `instances`.

## Priority
Rate by actual user value, never by novelty. **Blocker never applies.** High is rare: only for a product whose core job is discovery (a library, catalog, marketplace, content platform) that has no exploratory surface at all, or whose recommendations demonstrably trap users in a narrow cluster. Most findings are Medium or Low. Measurement findings are Medium when serendipitous surfaces already exist without any way to tell whether they help, otherwise Low. Use `tracker: Feature`, and `root_cause: never-considered` or `intentional-scope` with the readings in `interpretations` when focus may be deliberate.
