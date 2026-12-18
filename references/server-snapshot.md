# Historical analyses and server snapshots

Use with [SKILL.md](../SKILL.md) when organizing downloaded server or cluster files, reconstructing a historical run, or recovering an entry point from logs. Apply the same authorization, stage boundaries, and completion criteria as for local projects.

## Establish the run and scope

Treat scripts, logs, results, and partial inputs as a snapshot. Classify each file by role before placement. Organization alone allows evidence-based adaptation and checks without analysis side effects. It does not authorize deleting, renaming, rerunning, or regenerating existing results by default. For downstream work, reuse suitable products without reorganizing or rerunning upstream steps.

When restoring historical analyses, first seek the original run script, complete commands in software logs, and job submission scripts, then check the README or configuration. Results provide supporting evidence only; do not use them to guess original parameters. Association with the same run matters more than a fixed source ranking. Check available job identifiers, output prefixes, paths, versions, and time records; timestamps alone do not prove association. If conflicting sources cannot be resolved, state the conflict and "cannot be confirmed from existing records." Do not assume a script is always more reliable than the actual execution log.

Verify that the script belongs to the run. A current script may be useful even if historical logs are missing. Do not claim it produced the old results without evidence. If no usable script exists, recover supported logic from software logs, job stdout, or recorded commands. Check whether known inputs can resolve hardcoded paths or missing intermediates before concluding a step is unavailable. Never replay deletion, upload, or installation commands on the authority of a record alone.

Check partial records against the requested start and end points. Document missing upstream steps outside the scope. If an irreplaceable input, parameter, or step remains missing within scope, raise a specific error before that step starts, document recovery conditions, and report incomplete adaptation or execution as applicable. A placeholder does not restore an entry point. During organization alone, record conflicts without modifying historical logs or regenerating results.

## Place inputs and preserve evidence

- When organizing server snapshots, place small inputs that were actually used, are currently available, and are reasonable in size into `input/` without changing their content. For accessible large inputs, prefer links in `input/`. If links are unavailable, retain verified external references rather than forcing copies for directory consistency.
- For inputs not downloaded, not currently found, or still located externally, centralize references supported by evidence in the Input section of `readme.md`. For each item, record its purpose or filename, original path, source script or log and a locatable position within it, verified local path or override mechanism, and current accessibility. Use "unverified" for unchecked accessibility; do not label it accessible. Record the input path, not the log's own path.
- If only logs are available and no local inputs exist, still create `input/` and retain the information above in `readme.md`. Do not create fake data, empty data placeholders, or broken links. If an original record provides only a relative path and its working directory cannot be confirmed, preserve the path and mark "absolute path cannot be resolved." If logs provide no input location, write "cannot be confirmed from existing records" rather than guessing. Preserve filename prefixes required by the original software and check required companion files.

Use an original server path as an overridable default only when supported by provenance. Confirm access on the execution side before use.

When organizing server or cluster snapshots, place only analytical data and images in `output/`. Preserve existing software logs, job standard output and errors, command records, and other raw execution evidence at their original or explicitly authorized archival locations. Cite source records and minimal necessary diagnostics in `readme.md`. Do not automatically delete this evidence, import it into `input/` or `output/`, create new log directories, or add an archival layout.

Place only data and images confirmed to belong to the target analysis. Do not combine unrelated tasks or evidence from different runs. For filename conflicts, retain both products and distinguish them within `output/` using traceable run identifiers; do not overwrite either. Preserve original filenames for native data products. Rename only for a confirmed conflict or user request, and document the mapping in the existing README. If retained source records prevent the requested layout and no authorized archival location is available, preserve them and report the structural constraint.

## Document and check

For server snapshots, `readme.md` must also briefly record the following. In Input, distinguish local files, links, and inputs not downloaded; centralize key original server paths, sources, and access status. In Method, cite the existing script or log supplying commands or parameters and its source location. In Run, state the interpreter, working directory, overridable paths, known missing dependencies, and minimal necessary diagnostics. In Output, list core data and image products and cite corresponding execution evidence retained at source. For information that existing records cannot establish, write "cannot be confirmed from existing records." Do not guess or create a separate provenance report.

Merge relevant data and method notes from scripts or configuration into that README. State the covered scope and provenance limits. Distinguish original results, recovered commands, checked prerequisites, unverified conditions, and any new products.

Verify unchanged file contents during placement, references and accessibility, evidence for the adapted commands, and disclosure of gaps and conflicts. Run appropriate static checks and preflight without starting the analysis for organization alone. Choose checks suited to the operations, avoiding repeated full scans of large files solely to confirm placement. Historical products do not establish successful reproduction.
