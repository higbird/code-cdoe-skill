# Environment Checks, Recovery, and Analysis Entry Points

1. Use the project's existing environment and specified interpreter. Without a project convention, resolve and verify the interpreter from the user's configuration, then PATH. Report an unavailable specified path rather than silently switching. Avoid hard-coded machine paths and disk-wide searches.
2. On the execution side, verify the system, architecture, interpreter version and location, input readability, output writability, and required external programs. A pure R analysis does not need the Python runner; do not assume Bash is available on Windows.
3. For R, check R.home(), .libPaths(), individual package versions, and loading errors. Determine required dependencies from the project's code and declarations, including dynamically loaded packages. Distinguish a missing runtime, a package absent from the active libraries, loading failure, version conflict, and permission error.
4. Continue when the environment is usable. Add an omitted library path only after verifying compatibility with the current R and architecture. Do not copy binary libraries from another system. Use the same R and library configuration for checks, installation, and analysis.
5. Restore dependencies, recheck, and continue within existing authorization. If installation needs approval, identify the packages, sources, destination, and operation, pausing only dependent work. Do not automatically upgrade packages, change system settings or methods, or upload data.

For Python stages, follow [Python stages](python.md) to verify interpreter identity, importability, version requirements and recovery in the selected environment. Apply both guides for mixed R and Python projects. The optional [Python preflight](../scripts/python_environment.py) has no third-party dependencies.

## Verify both the interpreter and package libraries

A fixed Rscript path fixes the runtime, not the libraries. Record its resolved absolute path and reuse the same interpreter and startup configuration for checks, recovery, and analysis. In `readme.md`, document the verified command, working directory, interpreter resolution, and environment. Pass required execution paths to `code.txt` through arguments or environment variables. Do not add separate documentation or configuration files or embed machine-specific paths in the general skill. Do not parse `readme.md` as configuration.

In the failing execution environment, record R.home(), R.version.string, .libPaths(), the working directory, the library-related R_LIBS, R_LIBS_USER, and R_LIBS_SITE variables, and whether the project environment is active. Distinguish the startup directory from a directory later selected with setwd(); setwd() does not rerun startup configuration. Check whether startup arguments bypass .Rprofile/.Renviron. A check with --vanilla cannot substitute for an entry point that relies on those files. Do not expose unrelated environment variables or credentials from configuration.

## Handling preflight failures

- Package absent from active libraries: verify the interpreter, execution account, project activation, and declared library directories. If previous environments or installation records exist, check only candidate locations supported by that evidence; do not scan the entire disk. A package in another library is not necessarily compatible. Do not merge old version-specific libraries without checking. After repairing paths, recheck through the same entry point.
- Package present but loading fails: preserve the original error and investigate missing dependencies, DLL or system dependencies, version conflicts, and permissions. Do not label every failure as a missing package or begin with reinstallation.
- Continue authorized analysis after recovery and successful rechecking. A request only to organize files does not authorize analysis execution during dependency checks.
- Complete required checks that do not depend on the failure and distinguish established blockers from unchecked conditions. Local success or failure does not establish the cause of a remote failure.

Add the minimum diagnostic evidence to the existing README: the interpreter and startup command, active libraries, package status and relevant original errors, attempted recovery and recheck results, and any remaining specific operations. Mark unverified execution conditions as "not verified"; a status summary is not the original error. Report completed organization separately from blocked analysis.

The agent maintains these records in `readme.md` separately from script execution. Preflight may emit technical status and errors to the console, but `code.txt` must not generate descriptive documents or modify the README. Keep diagnostic reports and logs out of stage data and image directories; preserve necessary original failure evidence at its source or an explicitly authorized archival location.

## Executable R preflight

For standalone stages, embed the necessary check and require functions from `scripts/r_environment.R` in `code.txt` or use equivalent self-contained checks. Avoid installation code or runtime dependence on the skill directory. Document dependencies in `readme.md`. For existing integrations that require the skill, pass its loaded location explicitly as skill_root. Only those integrations may source the helper as below. Do not create `input/src/` or hard-code machine paths.

```r
source(file.path(skill_root, 'scripts', 'r_environment.R'))
# Interface example only; use this project's actual dependency list.
require_r_environment(c('stats', 'utils'))
# Run this entry point's analysis code after preflight succeeds.
```

check_r_environment returns individual package status without exiting for missing packages. require_r_environment raises an error on any failure, which must propagate to the process exit code. Pass an existing library directory through `library`; use `versions`, for example `versions=c(package='verified-version')`, for exact version checks. Do not catch errors and continue the analysis.

The default check does not access the network or create directories; package loading may run initialization code. writable_hint is only a permission hint. The script does not discover R, infer dependencies, or determine the system's build environment. Library settings remain active in the current process. A separate R process must activate the same environment or configure the libraries again.

## Recovery

- Existing renv or similar environment: use its existing activation and lockfile restoration rather than bypassing the lockfile with a general installer. Recheck in a new R process after restoration. Preserve verified versions, source repositories, and pinned commits.
- No lockfile and installation authorized: create a specified project or user library and call install_missing_r_packages(packages, library, repos) with the same R and an explicit repository. Request only missing packages and their required dependencies. Dependency resolution may introduce other versions; this function is not a version-restoration tool and offers no rollback on failure. Before delivery across machines, verify required versions and the environment and document them in `readme.md`. Maintain existing lockfiles; create a new one only when the user explicitly requests it, not by default for each stage.
- Installed package fails to load or has a version conflict: diagnose from the original error. If needed and authorized, create a new isolated environment rather than reinstalling without evidence. Report network, mirror, system-library, and compiler errors separately. Do not automatically change sources or remove installation locks.
- Offline: reuse a compatible, verified cache. Without one, report the blocker. renv does not install R itself or all system dependencies. A container or remote environment may be proposed for complex system requirements, but do not deploy, upload, or incur costs by default.

## Portable execution

- Resolve local data and output paths from the saved script. Use the innermost source file in R, then the command line script path for Rscript. A saved RStudio editor path may be used for interactive selections when it matches this module. If ambiguous, prompt for the script or fail clearly. Never silently use an unrelated working directory. Avoid changing the caller's directory or workspace. Create a missing output directory when appropriate.
- Keep `code.txt` directly executable. Document `source(file.choose(), encoding = "UTF-8")` for a standalone R entry point that resolves its own path, and `Rscript "/path/to/code.txt"`. Provide a console fallback when an editor treats TXT as plain text. Keep host integrations optional. Verify the configured project launcher where required without making it a mandatory file for a detached copy.
- When verification is authorized, copy only the stage to a clean unrelated path with spaces and, where supported, Unicode. Start with empty output. Check for escaping links and hidden dependencies. Run from another directory, inspect exit status, new data, plots, required labels and input integrity, and compare with references at appropriate tolerances. Verify requested IDE or kernel sessions separately. A simulated session or command-line run alone cannot establish IDE support. Do not overwrite prior results to test relocation.

## Large inputs

- For plotting or downstream stages, prefer validated result tables containing all required records, identifiers, columns, units and metadata. Document upstream versions, transformations, scope and limits. Do not sample, alter precision, or replace raw inputs needed for full reproduction. Retain companion files.
- Estimate bytes, space, transfer constraints and authorization. Use lossless compression or streamed/chunked reads when appropriate and verify the reader. Do not create large copies or transfer data without applicable approval.
- For local reuse, prefer verified read-only links or explicit, overridable data roots. Check readability, version or checksum, expected schema and matching IDs. Never write through shared links. Record the source, verification and reconnection steps. Mark this mode as dependent on shared data.
- For a standalone handoff, materialize required data in `input/` and test the detached copy. If this is infeasible, disclose the missing data and provide verified restore instructions. A pointer or an inaccessible shared path is insufficient. Never invent a portable result.

## Layout and validation

Environment exceptions to the four-part stage layout are limited to existing environment files that must remain in place, such as .Rprofile, renv.lock, renv/, and .venv, or new environment-tool metadata explicitly requested by the user. Explain their purpose in `readme.md`; do not delete or damage an existing environment to simplify the directory. Prefer the overall project's environment rather than creating a lockfile or environment directory for each stage. Keep software and package versions, dependency descriptions, and installation or recovery instructions in `readme.md`, without additional configuration or environment-description files in `input/`. Package libraries and caches are neither research inputs nor results; do not put them in input/output or copy machine-specific libraries into a release package.

Report validation separately for directory relocation, actual Python or R preflight and failure blocking, isolated-library recovery, each system and architecture, and real clients. Simulated errors test control flow, not live network installation or cross-platform validation. Claim support only where evidence exists.

References: [R library search paths](https://stat.ethz.ch/R-manual/R-devel/library/base/html/libPaths.html), [renv and its scope](https://rstudio.github.io/renv/articles/renv.html).
