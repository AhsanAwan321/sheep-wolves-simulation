---
status: open
opened: 2026-11-18
closed:
commit:
---
# running=False once the sheep are gone isn't tested with wolves

Found by the wolves final review (2026-11-18). The wolves spec's Tests section
lists "`running` is `False` once the sheep are gone". Only the sheep-only
tests check `running`, so changing it to count sheep and wolves together
passes every test, and `run.py` would then keep stepping a field of starving
wolves.

**Done when:** a test where there are no sheep but some wolves (or wolves eat
the last sheep) asserts `running is False`, and fails if wolves are counted.
