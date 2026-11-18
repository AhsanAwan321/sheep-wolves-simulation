---
status: open
opened: 2026-11-18
closed:
commit:
---
# No test checks that a wolf picks its sheep at random

Found by the wolves final review (2026-11-18). The spec says a wolf eats one
of the sheep on its cell "chosen at random with the model's generator".
Changing `self.random.choice(prey)` to `prey[0]` in `Wolf.eat()` passes every
test.

**Done when:** a test with several sheep on one cell, over several seeds, sees
more than one different sheep eaten, and fails with `prey[0]`.
