---
paths:
  - "**/*.rb"
  - "**/*.rake"
---

# Ruby / Rails

- **PREFER** isolating presentational logic from domain model logic. Models should provide the core data, while other classes then use that model.
- **PREFER** approaching problems based on the nouns and verbs that are involved. Nouns are often models / classes, while verbs are the ways those models interact with one another. Predicate methods allow you to ask questions of those nouns.
- **PREFER** a lazy memoized class method (`def self.all; @_all ||= [...].freeze; end`) over a constant when a class needs a registry of its own instances. A constant is evaluated while the class body loads, so it forces private methods above it.
- **PREFER** what Rails and Active Record already provide over hand-rolled equivalents, e.g. an association over a `find_by` on the foreign key, `dependent: :destroy` over database-level cascading deletes, `reversible` inside `change` over separate `up`/`down` methods, Active Record's own class-resolution helpers over `constantize`/`safe_constantize`, and AR-generated SQL over hand-written strings. Look for a built-in before writing a helper.
- **NEVER** add custom behavior to a monkey-patch copied from an upstream fix (e.g. under `lib/core_extensions/`). Keep it byte-identical to upstream and put the custom behavior in the app code that consumes it, because the patch gets deleted at the upgrade that ships the fix.
- **NEVER** run `db:test:prepare` explicitly. The test database is automatically maintained by Rails as part of test setup.
- **ALWAYS** commit `db/schema.rb` exactly as the dumper writes it. Never hand-sort columns; if it was hand-edited, regenerate it (e.g. `bin/rails db:schema:dump`).
