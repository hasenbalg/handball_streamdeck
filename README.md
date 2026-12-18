# ⚠️ This project has moved — Python version retired

The Python Stream Deck controller is **retired**. It has been ported to
Go and merged into the scorebug repository:

**→ [hasenbalg/handball_scorebug — `streamdeck/`](https://github.com/hasenbalg/handball_scorebug/tree/main/streamdeck)**

The Go controller is a self-contained binary (no Python, no pip, no
driver setup) built by a container in the scorebug's compose stack and
downloadable from the scorebug itself under `/download/`.

The button layout, live state dots and reconnect behaviour of this
repo were carried over 1:1 (see
[`streamdeck/internal/layout`](https://github.com/hasenbalg/handball_scorebug/tree/main/streamdeck/internal/layout)).

Context: [handball_scorebug#69](https://github.com/hasenbalg/handball_scorebug/issues/69)
and [PR #70](https://github.com/hasenbalg/handball_scorebug/pull/70).

This repository is archived and kept read-only for history.
