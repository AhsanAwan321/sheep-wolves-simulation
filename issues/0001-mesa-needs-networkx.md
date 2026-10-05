---
status: done
opened: 2026-09-30
closed: 2026-09-30
commit: 00a6e46
---
# Mesa 3.5.1 imports networkx but doesn't require it

CI failed on `3e7ed91` while collecting `tests/test_environment.py`:
`ModuleNotFoundError: No module named 'networkx'`. Mesa 3.5.1's
`mesa.discrete_space` imports its network grid on every `import mesa`, but
lists `networkx` only under optional extras, so a plain `pip install mesa`
can't be imported.

Fixed by adding `networkx` to `requirements.txt`; the spec and plan say why.

**Done when:** `import mesa` works after `pip install -r requirements.txt`, in
CI and in the rebuilt container.
