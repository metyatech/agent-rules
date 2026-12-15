TypeSafe documents a 64k-token per-request and 32k per-question limit:
https://docs.typesafe.ai/models. Observed Jevwire rank calls on broad
selections failed with max_tokens_exceeded, while semicolon-separated glob
patterns produced no_matches. The bounded-input and single-pattern guidance
addresses these failures without changing the pinned upstream package.
