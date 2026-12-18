---
name: code-cdoe-skill
description: Organize independently runnable and verifiable research stages with input/, output/, code.txt, and readme.md. Use to create or organize analysis modules, maintain Bash/R/Python scripts, rerun results, restore entry points from evidence, or repair figures. Analysis and supporting plots can share a stage; independent downstream analyses need separate layouts. Keep input/ and output/ limited to data and analytical images. code.txt performs analysis and visualization; the agent separately authors documentation and requested interpretation in readme.md. Protect raw data and verify actual execution. Do not create project structures for concept explanations, paper reading, or local code questions.
---

# Lightweight Research Analysis Workflow

Use this workflow to organize, run, and check script-based research analyses, including bioinformatics and statistics. Execution checks cannot establish experimental design, method suitability, or scientific interpretation.

## 1. Scope and authorization

Subject to higher-priority instructions and permission boundaries, resolve tradeoffs in this order:

1. User authorization, raw data protection, and result correctness.
2. User-confirmed methods, parameters, reference versions, and applicable project conventions.
3. Repeatable execution, necessary result provenance, and validation.
4. Simple structure, concise file sets, and consistent naming.

Choose the simplest adequate solution. Keep the fewest files consistent with required dependencies, data versions, validation, failure evidence, and requested deliverables. Do not create extra work for conventions or reporting.

Identify the objective, target directory, reference files, existing entry points, inputs, outputs, and environment. Start large projects with the README, input manifests, and a shallow listing. Inspect relevant headers, regions, and statistics. Avoid recursive raw-data scans, full table dumps, and unnecessary line counts. Perform full validation when scientifically required.

Match actions to the request:

- Explain or diagnose read-only. For drafts, provide code or specifications without running analysis. Do not create layouts for concept questions, paper reading, or local code explanations.
- For new stages or explicit organization, use the four entries below. Organization includes placing files and adapting an entry point supported by evidence. Check it without starting the analysis unless execution is authorized.
- For changes or reruns alone, keep valid layouts and entry points. Prefer minimal edits to the existing script and README. Preserve unrelated changes. Avoid incidental renaming, migration, splitting, or refactoring.
- To run or regenerate results, execute the authorized steps and validate the current products. A preflight, dry run, or submitted job cannot satisfy that request.

Honor existing valid approvals and obtain any separately required approval for charges, external uploads, installation, publication, or stage execution. An unmet approval blocks only dependent actions.

Protect raw data. Do not overwrite, delete, rename, or modify it without authorization. Write transformations to derived products. Classify files before placement. Preserve necessary execution evidence, unrelated files, and files with uncertain ownership or retention requirements. Do not reclassify or duplicate files to fill directories. Report unresolved constraints instead of forcing a layout or claiming completion.

## 2. Execution context and required references

Use the host's file and terminal capabilities in Claude Code, Codex, or Hermes Agent without assuming specific tools, models, plugins, or SDKs. Locate skill resources relative to the loaded `SKILL.md`. Keep the skill directory separate from the analysis project. Use the README's working directory and quote paths for the actual shell. Do not assume Bash is available.

Before execution, confirm the terminal can access the required skill resources, project, and interpreter. Resolve container, sandbox, or remote path differences within authorization. If access or capabilities are limited, complete feasible checks and report unexecuted work. Loading a skill does not prove it ran.

Apply every relevant guide, including when scenarios overlap:

- **Historical runs** — Before organizing server or cluster snapshots, reconstructing historical steps, or restoring commands from logs, read and follow [Historical analyses](references/server-snapshot.md). Preserve records at source or an explicitly authorized archive. Never infer parameters from results.
- **Environment** — Before running analyses or diagnosing dependencies, read and follow [Environment checks and recovery](references/environment.md). Apply the same checks to the actual entry point.
- **Python** — For Python stages, follow [Python stages](references/python.md). Verify the actual interpreter, imports and versions. Keep the entry point independent of the skill. Support terminal, IDE and notebook execution from another directory.
- **Existing runner** — Before maintaining an integrated workflow, read and follow [Tool reference](references/tools.md). Use `scripts/analysis_workflow.py` only for explicitly authorized maintenance of existing runner workflows. See the compatibility rules below.
- **Host integration** — See [Host integration](references/agents.md) for installation, invocation, backend paths, and client acceptance checks.

## 3. Stage boundaries and decisions

Define the question, start and end points, inputs, confirmed methods and key parameters, expected products, and validation criteria. No separate plan file is required.

Distinguish existing upstream products, the current steps, and subsequent steps. Check existing intermediate products for format, required fields, sample correspondence, and verifiable provenance. If a product meets the current input requirements, an entry point may start from it; state any limits on verification of its upstream source or version. Missing raw inputs outside the scope must not block downstream work. If the user explicitly requests full reproduction from raw data, do not reduce that scope without authorization.

Block only dependent work when inspection cannot recover a required input, parameter, or step within scope. Distinguish unchecked conditions, confirmed absence, permission errors, and service failures. Continue independent authorized work.

One stage takes defined inputs to reusable results that can be run and checked independently. Combine necessary sequential computations and their diagnostic or result plots. Single-cell processing, dimensionality reduction, clustering, QC and UMAP plots may share a stage, as may differential expression and its plots. Do not split by function, command, intermediate, rerun, figure count, or palette change.

Separate downstream analyses that take completed reusable results and require independent execution and checking, even when one script currently combines them. Examples include enrichment after differential expression, pseudotime or cell communication from a completed cell object, and COJO after GWAS. Give each its own four entries, using upstream products or valid links in its `input/`. Do not combine independent stages to reduce directories.

### Reference methods and conflicts

If a user-confirmed method has a clear problem, explain the evidence and implications. Do not silently substitute another method or present results from a questionable method as reliable conclusions.

When fixing similar issues, first scan for affected occurrences within the requested scope. If the user asks to fix all such issues, cover every affected result and panel after the repair. Preserve specified reference methods and parameters. If the reference code is questionable, explain the issue first; do not copy known errors to obtain a consistent appearance.

Code alone cannot establish historical execution or intended methods. Resolve disagreements among code, configuration, README, and result descriptions using the current request, confirmed methods, and specified reference version. For example, verify whether FDR < 0.05 or P < 0.05 was intended before reconciling a discrepancy. Clarify missing or conflicting choices affecting scientific meaning before dependent computation. When authorized and intent is clear, correct the erroneous source, synchronize documentation, and rerun affected results if requested. For historical organization alone, document differences and preserve original records.

## 4. Four entries per new or organized stage

Use the specified directory itself as the stage root, e.g. `a/`. Otherwise a short numbered name such as `03_GWAS/` is fine. Keep exactly one lowercase `readme.md` alongside the entry point.

- `input/`: Only actual stage input data, analytical images, or necessary valid links to those inputs.
- `code.txt`: Only the directly executable analysis and visualization script, with parameters, path handling, and checks required for execution.
- `output/`: Only analytical data and images or plots generated by the stage script.
- `readme.md`: Agent-authored documentation for data, methods and parameters, versions, dependencies, execution, provenance, validation limits, and requested interpretation.

Classify files by purpose, not extension. Analytical data, including structured TSV, CSV, or TXT tables of results or summary statistics and serialized objects such as RDS, are allowed. A table format does not make narrative a data product. Narrative descriptions, standalone captions, interpretations, summaries, and reports are excluded from `input/` and `output/`, including images or PDFs whose primary content is prose. Plot titles, axes, legends, and data labels remain part of visualization.

`code.txt` performs analysis and visualization only. It must not directly or indirectly assemble, render, generate, or write descriptive text or report files anywhere, write or update `readme.md`, or invoke a report writer or LLM to produce narrative. Essential execution comments, command help, errors, and dependency preflight messages remain allowed. Structured data written as text is analytical output, not narrative.

Keep both directories even when empty. Record unavailable inputs, their known locations and accessibility, or the absence of results in the README. Do not fill gaps with fake data, broken links, explanatory files, or unauthorized runs. Keep source code, configuration, execution logs, reports, temporary files, caches, and package libraries out of both directories. Never treat this stage's results as its inputs. A cleaned table can be an input to a later GWAS stage.

### Direct execution

Adapt existing analysis and helper logic into `code.txt` within scope, preserving algorithms and parameters. Make it run directly with the documented interpreter, e.g. `bash code.txt`, `Rscript code.txt`, or `python code.txt`. A command list to copy manually or a wrapper around `input/src/` is insufficient. See the [minimal example](assets/minimal/readme.md) for a table and its plot.

Do not create `input/src/`, `config.json`, `workflow.json`, `paths.md`, or separate environment reports. Keep executable parameters in the script or its command-line arguments. Keep the README for human readers. Pass execution settings directly to the script. Do not refactor existing workflow managers, packages, or required resources simply to fit the layout. If conversion is unsafe, explain why and which part remains incomplete.

### Data paths and provenance

- New or reorganized stages must run after copying the folder alone, given documented software and packages. Resolve paths from the saved entry point, independent of the caller's directory. Keep helpers and confirmed parameters inside `code.txt`, record their provenance, and require no sibling, archive, external config, launcher, or installed skill by default. Respect existing project contracts and disclose exceptions.
- For R support Rscript and RStudio. Follow [portable execution](references/environment.md#portable-execution) for script location, standalone preflight, and relocation checks. Document a working console command even when the editor treats `.txt` as plain text.
- Document external or missing inputs in the README's Input section with purpose or filename, original path, source and location within it, verified local path or override, and access status. Mark unchecked access "unverified". Preserve software prefixes and check companion files.
- Bundle actual required inputs. For very large data use the smallest scientifically sufficient, verified inputs for the agreed scope. If copying is costly, follow [large inputs](references/environment.md#large-inputs) and distinguish shared-data operation from an independent delivery. Never silently narrow scope or claim that external links travel with the folder.
- A link does not pin a version. Retain explicit versions, checksums, other verification evidence, or suitable snapshots for historical reproduction.
- Locate software through the configured environment. Centralize any required absolute installation paths separately from data paths.

## 5. Environment and execution

Prefer the project's interpreter, venv, conda, renv, container, and lockfiles. Preserve and maintain required resources such as `.Rprofile`, `renv.lock`, `renv/`, and `.venv` in place. Document actual locations and use. Create new lockfiles, containers, or submission materials only when requested and explain exceptions. Do not promise unverified reproduction across environments.

Follow [environment checks](references/environment.md) on the execution side. Verify the interpreter, startup configuration, required packages and external programs, permissions, and input/output access. For R, integrate `require_r_environment` from `scripts/r_environment.R` into the actual entry point or reuse an equivalent project preflight. Check `R.home()`, `.libPaths()`, versions, and loading errors. A fixed Rscript path does not fix the active libraries.

Preserve original errors. Distinguish missing runtimes, packages absent from active libraries, load failures, version conflicts, and permission errors. Use the same interpreter and library configuration for checks, recovery, and analysis. Repair within authorization, recheck, and continue authorized execution when ready. When approval is required for installation, specify packages, sources, destination, and operation. Cite preserved evidence and record minimal diagnostics and unresolved dependencies in the existing README. Keep version inventories and environment explanations out of the script.

Keep thresholds, covariates, PC counts, windows, permutations, thread counts, and seeds synchronized between actual commands and documentation. Set and record seeds for sampling, splitting, permutation, bootstrap, and similar operations. State residual nondeterminism and use numerical tolerances where necessary. Seeds alone cannot guarantee identical results across hardware or parallel implementations.

Once prerequisites pass, actually run all requested steps. Use the project's documented entry point, working directory, and environment. Protect results as below before writing. Check the exit status of the main process and called programs. If a cluster, cost, permission, or other prerequisite blocks execution, complete feasible checks and identify exactly what remains unverified.

## 6. Retain and update results safely

Keep results directly in `output/` by default. Include downstream data and intermediates with clear reuse value. Preserve and explain software-required structures only for analytical data or images. File count alone does not justify nesting. Do not add `runs/<date>/`, `runs/<run_id>/`, receipts, management state, or per-run copies.

Preserve original software logs, stdout, errors, and command records at source or an explicitly authorized archival location. Cite relevant evidence in the README. Software diagnostics may remain in runtime or temporary locations. Preserve failure evidence while diagnosis is incomplete. Do not introduce a logging system, log directories, or permanent diagnostic artifacts.

Use short, identifiable names for new products, such as `assoc.tsv`, `sig.tsv`, and `manhattan.pdf`. Avoid repeating the module name or using ambiguous names such as `a.tsv` or `1.pdf`. Do not manage iterations with `new/fixed/final` or combinations of these labels.

Follow the user's requirements and actual use when choosing figure formats. If unspecified, prefer whichever of PDF or PNG is suitable. Provide other formats as needed for editing or submission; do not generate batches of unused formats.

Reuse a parameterized entry point for matching methods and formats. Replace inputs sequentially only when old results need not be retained. Distinguish cohorts, batches, models, or parameter sets being compared with meaningful identifiers mapped to inputs and actual parameters, e.g. `assoc_discovery.tsv` and `assoc_replication.tsv`. Respect retention requirements. Avoid whole-project copies for routine repairs.

### Safe replacement

A rerun updates the stage's corresponding target products. Before overwriting, establish which results the run will generate and which result set must remain consistent. When protected replacement is needed, generate and validate products in a temporary location exclusive to the current run, then replace the final products. After success, clean up staging files and temporary recovery copies rather than retaining them as permanent `runs/` history. Do not empty all of `output/` at the start of each run or delete unrelated results or results still needed for comparison.

Treat data and plots that need simultaneous updates as a group, and associate cited execution evidence with the correct run. Do not pair old logs with new results. Replacing multiple files one by one is not inherently atomic. Use a recoverable replacement approach when necessary to avoid presenting a mixture of old and new results. Keep temporary recovery copies only for valid products that may be replaced by this run, and clean them up after success.

On failure, preserve the last valid results and identify them as belonging to an older run. If an existing workflow cannot isolate outputs, first apply suitable protection and identify current-run products. State recovery and validation limits accurately; do not claim rollback guarantees that have not been implemented.

Clean only temporary paths created for this run whose purpose has ended. Verify targets before deletion; do not bulk-delete user files based on keywords such as `tmp`, `old`, or `log` in filenames. Preserve necessary evidence while diagnosis is incomplete so cleanup does not obstruct it. After explicitly authorized deletion, check remaining files and state recovery conditions.

## 7. Validation and delivery

Assess the requested states separately. Completion requires all applicable criteria. Report unrun steps, partial products, blockers, and validation limits with the requested deliverables.

- **Structure organization**: Files are placed appropriately, content is preserved, and references and accessibility are recorded accurately.
- **Entry point adaptation**: Existing scripts are connected into valid execution logic for the declared scope, with paths, task selection, and dependency checks adapted. If static checks pass but execution has not occurred, state that without claiming successful execution.
- **Actual execution**: Authorized steps have run, and exit status and failure information have been checked.
- **Result validation**: Expected products and necessary content checks pass, with old results clearly distinguished from current results.

A placeholder cannot satisfy adaptation. Distinguish valid empty results from unrun or failed analyses. Check execution wiring, paths, task selection, dependencies, and necessary static and preflight checks without analysis side effects for organization alone. Historical figures, caches, logs, and previous successes cannot establish current execution. For snapshots also apply the [historical checks](references/server-snapshot.md).

### Execution and products

- Check errors from the main process and called programs. Do not report success after catching errors and continuing execution.
- Confirm that the expected result set was generated by the current run, and check counts of missing, nonempty, and zero-byte files. Temporary output locations and before/after comparisons can help identify current products; timestamps alone do not establish correctness.
- Identify valid empty results. For example, a header-only `sig.tsv` may be valid when no significant associations are found. Do not fabricate records to pass a nonempty-file check.
- Old results not regenerated, partially checked subsets, and residual products from abnormal exits cannot establish complete success.

### Data and statistical content

Select checks for the task's scale and main risks. Examples include:

- Sample ID uniqueness, sample matching, group labels, and input/output sample counts.
- Required columns, missing and infinite values, units, value ranges, and output structure.
- Consistency of actual testing criteria, thresholds, and confirmed parameters.
- Known reference results or numerical tolerances; rerun only when repeatability needs to be checked.

Do not presuppose significance, effect direction, or a particular sample count to force results to fit a hypothesis. Validation criteria come from input requirements, method requirements, or reliable references.

### Figures

When rendering is possible, check final figures for blank content, clipping, and missing panels. Verify axes, units, groups, and consistency between figure statistics and result tables. If visual inspection is unavailable, state what was checked and the remaining limits.

Cover every affected panel when a repair affects multiple panels. Appearance-only changes do not require rerunning expensive upstream analysis, but confirm that reused data matches the current analysis version.

Passing checks does not establish that a research hypothesis is true or that scientific conclusions are confirmed. A successful run may still leave uncertainty in scientific interpretation.

### Agent-authored README

The README should let users understand the purpose, inputs, methods and parameters, environment and execution instructions, and results without reading the code. When interpretation is requested, the agent inspects actual analytical products and separately writes evidence-grounded descriptions, captions, and interpretation into the stage's `readme.md`; `code.txt` does not author or update it.

Write only relevant sections. Explain the entry point's start and end points, reused products, and provenance limits. In Run and Output distinguish completed states, missing items and their scope, historical results, and current products. Cite original execution evidence.

```text
Purpose: Analysis question and scope.
Input: Required files, key formats, data sources or versions.
Method: Confirmed methods, actual parameters, and their location in code.txt or how they are passed.
Run: Working directory, entry point command, software and package versions, required environment and dependencies.
Output: Core products and necessary interpretation, including valid empty results.
```

Do not explain code line by line, copy entire terminal logs, or write agent reasoning, self-checks, change reports, or "task completed" statements.

Do not generate `review.md`, `audit.md`, `summary.md`, `report.md`, `checklist.md`, `agent_log.md`, duplicate environment reports, or extra execution logs by default. This limits unnecessary new products; it does not authorize deleting existing files or waiving explicit delivery requirements.

Default explanatory prose belongs in `readme.md`, including data descriptions, field definitions, parameter explanations, versions, environments, minimal diagnostic evidence, and requested interpretation. Explicitly requested independent review reports, formal data dictionaries, or reproduction documents may be authored separately by the agent only at an explicitly named location outside `input/` and `output/`. They must never be generated by `code.txt` or its callees. This delivery exception does not extend every four-item layout.

### Before delivery

For authorized portability validation, run a relocated copy with fresh output from another working directory. Check the products and input integrity. Distinguish static review, CLI, and actual IDE verification. Organization alone does not authorize computation.

Confirm scope, methods and reference versions, data protection, preservation of unrelated changes, actual environment, and agreement between the README and execution. Check for mixed result versions and remaining staging files after success.

For new or organized stages list top-level items including hidden ones. Verify all four entries, even for logs-only snapshots. Allow only necessary existing environment metadata or explicitly requested exceptions. Inspect both data directories for prohibited content, including prose disguised as images. Check `code.txt` and its callees for narrative generation or README writes at any location. Verify evidence preservation and agent authorship of requested interpretation.

## 8. Existing runner compatibility

New stages run directly via `code.txt`. The optional Python 3.11+ standard-library runner's JSON configuration, dependencies, receipts, and recovery state apply only to existing authorized workflows. Even read-only runner checks need an existing contract. Do not create a contract, persistent state, or a multistage orchestrator just to use the tool.

Follow [Tool reference](references/tools.md) before maintenance. Locate configuration, source, outputs, and state. Preserve dependencies, locks, receipts, and recovery capabilities. Document actual differences in the README. Do not automatically install, migrate, or discard state. Authorized conversion requires adapting analysis and visualization to a direct entry point. Renaming directories or retaining `output/.analysis-state/` cannot satisfy the four-entry requirements.

The runner's plan, skip, or file-existence checks do not establish that the analysis ran in the current attempt. Incomplete configuration cannot reveal hidden dependencies or scientific criteria. After timeouts or incomplete recovery, first confirm that the original process and its child programs have stopped, then follow the tool reference; do not automatically release locks. Protected replacement covers only its declared scope. It does not isolate arbitrary script writes or guarantee atomic commits across the workflow or recovery after power loss. Set verification strength for large files according to actual reproduction requirements; do not automatically weaken it based on size or treat old checksums as current validation.
