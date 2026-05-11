# Julia Environment

Use this directory as the Julia project:

```bash
julia --project=julia -e 'using Pkg; Pkg.instantiate()'
```

This snapshot intentionally ships only `Project.toml`. A fresh machine should
instantiate the package set from the public Julia registry instead of relying on
local package paths from the original run environment.

If Julia reports repeated registry tarball checksum warnings, use a fresh depot
for the install:

```bash
JULIA_DEPOT_PATH="$PWD/.julia_depot" julia --project=julia -e 'using Pkg; Pkg.instantiate()'
```
