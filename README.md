# JCVI

JCVI compares genomes, identifies syntenic regions and draws comparative genome maps.

> If you use TAFFISH in your research, please [cite the TAFFISH paper](https://doi.org/10.1093/bioinformatics/btag825).

**TAFFISH Tool** · `jcvi` · `1.6.12-r1` · [Upstream](https://github.com/tanghaibao/jcvi) · [TAFFISH Hub](https://taffish.github.io/en/apps/jcvi/1.6.12-r1/)

**[Installation](#installation) · [Data and Databases](#data-and-databases) · [Quick Start](#quick-start) · [Usage](#usage) · [Inputs and Outputs](#inputs-and-outputs) · [Technical Details](#technical-details) · [Citation](#license-and-citation)**

## What's Included

JCVI 1.6.12 runs on Python 3.12. After `taf-jcvi`, choose `jcvi` followed by a module and action, `python` for scripts that use the JCVI API, or `jcvi-resources` to install and verify individual resources.

- **Sequences and annotations.** `formats.fasta`, `formats.bed` and `formats.gff` work with local sequence and annotation files. The image also includes BEDTools, EMBOSS, SAMtools, bgzip and tabix.
- **Genome comparison.** `compara.catalog` and `compara.synteny` identify orthologs and syntenic blocks. The image includes BLAST+ and LAST, the default MCscan aligner. It omits DIAMOND.
- **Graphics and images.** `graphics.synteny` draws static maps. `graphics.grabseeds` runs on the CPU. Its default Canny filter needs no model. Optional SAM segmentation requires a separate ViT-H checkpoint. Avoid `--watershed` with either filter.
- **Data.** GO and SO snapshots are available offline. Local `go-basic.obo` and `so.obo` files take priority. The resource helper downloads the yeast FASTA, GFF3 or SAM checkpoint only on request.

Some menu entries cannot run as shipped. Seven modules fail to load, including `formats.vcf`, which needs `pyliftover`. Eight actions in other modules need extra Python packages even for help. Six actions, including `apps.base mergecsv`, lack handlers. `apps.phylo` prompts for the path to Gblocks, which the image omits.

**Work on copies in a fresh directory.** JCVI can empty or replace an input and still exit 0. It can also reorder inputs or delete existing links. Use distinct new output paths and check the results. In `projects.pineapple`, even `agp --help` can overwrite files.

## Installation

New to TAFFISH? [Install TAFFISH](https://github.com/taffish/taffish-docs/blob/main/en/quick-start.en.md#install-taffish) and prepare a supported container backend first.

Container platforms: `linux/amd64`, `linux/arm64`.

Install this release with the following commands.

```sh
taf update
taf install jcvi 1.6.12-r1
```

## Data and Databases

<details>
<summary>Resources, Databases, and Platform</summary>

The image includes offline GO and SO vocabulary files. For their default
lookup, you can run the commands below without preparing either file.
Use a fresh directory to avoid accidentally selecting an older working copy.

#### GO and SO snapshots

**Use a new output name for every SO check.** Keep any previous result
and make sure the selected SO covers your input feature types. In
`formats.gff format --verifySO=verify -o checked.gff3`, an SO decoding
error stopped the command before it opened the output. Once SO loads,
JCVI truncates an existing output and checks types as it writes records.
A missing type on the second record left only the first record and returned
exit code 1. Select a compatible SO and rerun to a new file. With both
types present the test produced both records. Check for exit code 0 and
verify the record count and fields before replacing a previous result.

```sh
taf-jcvi jcvi formats.gff format genes.gff3 --verifySO=verify -o checked.gff3
taf-jcvi cat /opt/jcvi/share/ontology/NOTICE.txt
taf-jcvi sha256sum /opt/jcvi/share/ontology/go-basic.obo /opt/jcvi/share/ontology/so.obo
```

The default GO and SO loaders select their inputs independently. The log shows
the selected path. In Python, the second value returned by `GODag_from_GO()`
or `GODag_from_SO()` in `jcvi.formats.obo` gives that path.

| Working file (takes priority) | Default when absent | SHA256 of default |
| --- | --- | --- |
| `go-basic.obo` | [GO archive 2026-08-05](https://doi.org/10.5281/zenodo.21844811), file version 2026-07-26 | `b08d45b268b8c24ccb2513dbbbc7d4df9f6521c099b413f79eb31e06e0fa3bcc` |
| `so.obo` | [SO 2026-08-07](https://github.com/The-Sequence-Ontology/SO-Ontologies/tree/4340c143bac3578bba0c013d02e8c5f0e51ad14a) | `22a8f3ec2b49125dbb6cee8456f0bca86dd8c98f433165ffa4b554da4f155204` |

For another release, including a newer one, verify its source, terms and
checksum. Put only the desired file under the exact name in a new working
directory. A prepared OBO member can be copied from `/jcvi-resource/resource.data`
to that name. Moving the file aside restores the packaged default for that
vocabulary. An inaccessible or empty override, a dangling link or a parse
failure stops the call. Check the selected input and its checksum before
retrying. A successful parse does not prove completeness or compatibility
with future releases. Explicit paths to `jcvi formats.obo` keep their usual
meaning.

Keep the selected files, dates, checksums, creation source, terms and app
version with the results. A later run on a different date selects the same
bytes if the image and working files are unchanged. Vocabulary changes can
affect term validation. The [snapshot notices](docker/ONTOLOGY.txt) include
the upstream sources, sizes, licenses and citations.

#### Optional reference and model resources

Core genomics and classic Grabseeds need no trained model. Optional Grabseeds
`--filter sam` needs the official ViT-H checkpoint. The smallest reusable resource
is one assembly FASTA, matching GFF3 annotation, GO/SO OBO snapshot or fixed model.
Project-specific alignments/layouts remain explicit inputs. Three independent catalog
members are available; none is downloaded by default:

| ID | Fixed source | Download bytes | Installed payload |
| --- | --- | --- | --- |
| ensembl-r116-yeast-fasta | R64-1-1, release-116 FASTA | 3784201 | decoded FASTA |
| ensembl-r116-yeast-gff3 | annotation 63 under release-116 | 1091237 | decoded GFF3 |
| sam-vit-h-4b8939 | official SAM ViT-H checkpoint | 2564550879 | unchanged PyTorch checkpoint |

`jcvi-resources list` shows full URLs, source/decoded SHA256 and attribution.
Checksums are maintainer observations of fixed official files, not upstream
cryptographic signatures. This yeast example is not a universal reference.

#### Personal installation and read-only reuse

```sh
base="${TAFFISH_USER_HOME:-$HOME/.local/share/taffish}/resources/jcvi"
mkdir -p "$base"
TAFFISH_CONTAINER_BACKEND=docker TAFFISH_JCVI_RESOURCE_INSTALL_ROOT="$base" \
  taf-jcvi jcvi-resources install --resource ensembl-r116-yeast-fasta --resource-root /resource-install
export TAFFISH_JCVI_RESOURCE_ID=ensembl-r116-yeast-fasta
taf-jcvi jcvi-resources verify /jcvi-resource
taf-jcvi cp /jcvi-resource/resource.data reference.fa
taf-jcvi jcvi formats.fasta summary reference.fa
```

For Podman or Apptainer replace the backend value; help provides all three full
invocations. Installation needs network unless `--source` supplies exact cached
bytes. Verification and local analysis are offline. `--dry-run` previews the
source, target and conservative space estimate.

Discovery for the selected ID: personal root above, then
`/usr/local/share/taffish/resources/jcvi/ID`, then `/opt/taffish/resources/jcvi/ID`.
`TAFFISH_SYSTEM_HOME` can relocate the first site prefix from `/usr/local/share/taffish`.
`TAFFISH_JCVI_RESOURCE_PATH` overrides with one prepared unit; an ID also set
must agree. `TAFFISH_JCVI_RESOURCE_AUTO_MOUNT=0` disables discovery.
Invalid personal units fail closed rather than falling back to another site
copy. Automatic verification requires host Python 3 (standard library only);
the frozen host module and container installer use the same complete contract.
Without host Python, disable discovery and use the verified manual-bind path below.
Mount paths cannot contain colon or comma (backend syntax); valid root aliases
resolve physically. Ordinary spaces are supported for resource mounts, but JCVI
workflow shell calls still have the workflow path restrictions in Output Notes.

#### Administrator-once installation

An authorized administrator prepares the site parent once and invokes the same
wrapper with `TAFFISH_JCVI_RESOURCE_INSTALL_ROOT=/usr/local/share/taffish/resources/jcvi`.
The helper never calls sudo, escalates or changes an existing parent's owner.
Docker/Podman rootless stores and Apptainer availability follow site policy.
Final units are 0755 with 0644 files; parents must permit user traversal.
Ordinary users select the same ID without INSTALL_ROOT and receive read-only
mounts. They need not download again or change shared permissions.
Restricted resources require a licensed group and controlled store instead of
world-readable publication; follow their actual sharing terms.

#### Grabseeds SAM: install once, reuse without downloads

Choose `sam-vit-h-4b8939` instead of the yeast ID in the personal or administrator
installation command. This downloads about 2.6 GB; allow about 8 GB free during
installation (cache plus atomic staging). No weights are embedded in the image.
An administrator can install the same fixed unit at the site root once for all
ordinary users. Select it with the same resource variables on all three backends:

```sh
export TAFFISH_JCVI_RESOURCE_ID=sam-vit-h-4b8939
taf-jcvi jcvi-resources verify /jcvi-resource
taf-jcvi jcvi graphics.grabseeds seeds seeds.jpg --filter=sam --sam-checkpoint=/jcvi-resource/resource.data --notex --outdir=results -o seeds.tsv
```

The upstream JCVI path hardcodes ViT-H and runs on CPU; no CUDA/GPU flags are
needed or offered. Allow at least 12 GB available RAM and several minutes per
image; input complexity and CPU affect cost. Use a fresh writable work directory
and output directory. Inspect seed counts, masks and calibration before scientific
use. Classic `--filter=canny` needs no checkpoint and is the lower-cost alternative.
Do not combine SAM with `--edges` or `--watershed`. In the JCVI source, the
SAM branch skips the calculations those plot options need. See
[Grabseeds image options](#grabseeds-image-options) for a separate Canny limitation.

Do not replace the file with another SAM variant or an untrusted pickle model.
The helper accepts only the fixed official checkpoint bytes for model installation;
it inventories ZIP members without unpickling. Weight loading happens only when
the user explicitly invokes SAM. SHA256:
`a7bf3b02f3ebf1267aba913ff637d9a2d5c33d3173bb679e46d9f338c26f262e`.

#### Other fixed members and authorized imports

Use a fresh `local-*` ID, exact SHA256, type, snapshot and license note:

```sh
TAFFISH_JCVI_RESOURCE_INSTALL_ROOT="$base" taf-jcvi jcvi-resources install \
  --resource local-my-so-snapshot --resource-root /resource-install \
  --source so.obo --kind obo --sha256 SHA256_OF_AUTHORIZED_FILE \
  --assembly SNAPSHOT_ID --license-note '"Authorized use and sharing terms"'
```

For a public fixed HTTPS member, replace `--source` with `--url URL --bytes N`;
retain the kind, checksum, snapshot and license. Do not embed credentials or
bypass authentication. Obtain Phytozome/account-controlled inputs through the
official authorized route, then import only when storage/sharing is permitted.
GO/SO licenses are independent of JCVI; record the snapshot's terms (see
[GO citation policy](https://geneontology.org/docs/go-citation-policy/)).
[Ensembl terms](https://jun2026.archive.ensembl.org/info/about/legal/disclaimer.html)
allow unrestricted project data but retain third-party constraints.

The installer writes and validates a complete installed-member inventory and
READY marker for each selected unit, including a root with only one chosen member.
Each unit contains only `resource.data` (decoded text or unchanged model), `resource.json`
(source/identity/logical inventory), `SHA256SUMS` and `READY`. Verification
resolves root symlinks to physical directories before validation and read-only
binding; dangling or cyclic roots are rejected. Wrong identity, missing/extra
members, member symlinks, corruption or inventory mismatch remain errors.
Existing valid units are idempotent; changed data need a new ID.
Verification independently rechecks every member's contents after the semantic
inventory read; timestamps are not used as proof that the bytes stayed unchanged.
Read-only VM file sharing may refresh `ctime`; that alone triggers one additional
full validation. Changed contents, identity, modification time or permissions
still fail, including equal-size writes within one filesystem clock tick.
A private `.jcvi-install.lock` serializes installations in one store. New-member
installation validates all existing members; an unrelated broken member is not
silently accepted. No `--force` overwrite or automatic cache deletion is offered:
changed data need a new ID/root. Managed-resource discovery never downloads;
preparing one of these members requires an explicit helper installation.

INT/TERM clean only files and directories owned by this transaction, including
interruption before lock metadata is written. Existing staging/recovery directories
and partial downloads are retained. Parent/member replacement or unexpected files
fail closed with diagnostics; cleanup never follows their links. A valid completed
member is reusable without writes or network. On supported filesystems publication
uses no-replace rename; elsewhere an exclusively created directory becomes readable
only when READY is committed last. Readers reject any incomplete unit.

Interrupted HTTPS downloads resume from the checksum-named `.downloads/*.part`;
a zero-byte partial restarts normally, while oversized or checksum-invalid cache
fails without promotion. Inspect the specific cache or stale lock and its owner
before manual recovery; do not remove a live lock or sweep old staging trees.
Gzip is decoded during staging with ongoing free-space checks. Allow room for both
compressed and decoded data; permissions/disk exhaustion fail without replacing old data.

The JCVI default GO/SO lookup is separate from the resource installer.
As in TAFFISH 1.6.10-r1, JCVI reads each missing working file from the
read-only snapshots under `/opt/jcvi/share/ontology`. A local override
takes priority for that file. If it fails to load, move it aside to
restore the packaged default. JCVI passes the selected file to the
upstream parser without downloading or copying it into the working directory.

#### Manual bind fallback

Disable discovery, then bind one prepared read-only unit (replace the safe
absolute `/srv/jcvi/ID` path):

```sh
TAFFISH_CONTAINER_BACKEND=docker TAFFISH_JCVI_RESOURCE_AUTO_MOUNT=0 TAFFISH_DOCKER_RUN_ARGS='--volume=/srv/jcvi/ID:/jcvi-resource:ro' taf-jcvi jcvi-resources verify /jcvi-resource
TAFFISH_CONTAINER_BACKEND=podman TAFFISH_JCVI_RESOURCE_AUTO_MOUNT=0 TAFFISH_PODMAN_RUN_ARGS='--volume=/srv/jcvi/ID:/jcvi-resource:ro' taf-jcvi jcvi-resources verify /jcvi-resource
TAFFISH_CONTAINER_BACKEND=apptainer TAFFISH_JCVI_RESOURCE_AUTO_MOUNT=0 TAFFISH_APPTAINER_RUN_ARGS='--bind=/srv/jcvi/ID:/jcvi-resource:ro' taf-jcvi jcvi-resources verify /jcvi-resource
```

These are site/storage overrides, not mandatory per-run app flags.

</details>

## Quick Start

Use a copy of `assembly.fa` in a fresh writable directory and keep the original
elsewhere. JCVI can create indexes beside the input. **Choose a new file for
`ids.txt`.** Giving `formats.fasta ids` the input path as its output
(`-o` or `--outfile`) can empty the FASTA and still return exit code 0.
As a precaution, avoid links or other names for the same file.

```sh
taf-jcvi-v1.6.12-r1 jcvi formats.fasta ids assembly.fa -o ids.txt
```

Check the sequence identifiers in `ids.txt` against the original FASTA headers.
If you overwrote the input, restore a copy from backup and rerun with a new
output path.

Use **plain text** for `formats.fasta ids`. With one or two inputs and
`--description`, `--outfile ids.gz` replaced the text in an existing file
with an empty gzip stream before a `TypeError` (exit 1). Avoid `.bz2` too.
Source inspection shows the same binary write mode. Use a new plain file
and check IDs and descriptions before compressing the result separately.

## Usage

### Installation and Usage

Install TAFFISH and a working Docker, Podman or native Linux Apptainer backend.
Install this release from TAFFISH Hub.

```sh
taf update
taf install jcvi 1.6.12-r1
taf-jcvi-v1.6.12-r1 --version
```

The examples below use the installed `taf-jcvi` default alias; use the versioned
command when multiple releases coexist.

For the `graphics.synteny` example, use one sequence per track.
Check the [track layout and labels](#output-notes) before plotting.

```sh
taf-jcvi -- --help
taf-jcvi -- --version
taf-jcvi jcvi formats.fasta summary assembly.fa
taf-jcvi jcvi formats.gff summary genes.gff3
taf-jcvi jcvi compara.catalog ortholog species_a species_b --cpus=4 --notex
taf-jcvi jcvi compara.synteny mcscan species_a.bed species_a.species_b.anchors --iter=1 -o blocks.txt
taf-jcvi jcvi graphics.synteny blocks merged.bed blocks.layout --notex
taf-jcvi python analysis.py
```

Ortholog requires matching `species_a.cds` / `.bed` and `species_b.cds` / `.bed`.
Gene IDs, assembly and coordinates must match. See the
[official MCscan tutorial](https://github.com/tanghaibao/jcvi/wiki/MCscan-(Python-version))
for action-specific contracts.

For a local synteny plot, `--genelabels=GENE_ID` draws that gene at size 6 by default; `--genelabelsize=0` hides it. The default label angle is 25 degrees. Setting `--genelabelrotation=0` places text on the track, where it can overlap a neighbouring gene; use the default angle or a larger figure for dense tracks. Landscape heatmap percentages are scaled per track, not across tracks.

**Use BED copies for `graphics.landscape heatmap`.** The command can
reorder input BED files in place on both success and failure. For a short
span the plot can fail after writing sizes, merged BED files and bins.
Look for a readable plot even if those files exist. Start retries with
fresh copies in a separate directory. A longer test case produced a plot,
but the tests establish no general length cutoff. Preserve the real lengths.

Use positive values with `--window` divisible by `--shift`. A window of
200 with a shift of 70 failed before changing the working files. A shift
of 50 produced the plot and side files and reordered both BED inputs.

`graphics.align demo` reads `Ecoli.silico` from the working directory.
If it is missing, the demo stops with a file error. Supply the expected file,
rerun and check that the image opens. The demo samples fragments at random.

### Backend Usage and Capability Matrix

| Capability | Docker | Podman | Apptainer |
| --- | --- | --- | --- |
| CPU CLI / headless plots | Linux container | rootless Linux container | native Linux, read-only SIF |
| Prepared reference reuse | read-only volume | read-only volume | read-only bind |
| Explicit installer | actual writable volume, invoking UID | keep-id writable volume | ordinary-user writable bind |
| Grabseeds SAM CPU | external read-only checkpoint | external read-only checkpoint | external read-only checkpoint |
| GUI / GPU / service | N/A: not a JCVI interface | same | same |

Select one `TAFFISH_CONTAINER_BACKEND` value: `docker`, `podman` or `apptainer`.
Native images target Linux amd64 and arm64. macOS uses Docker/Podman Linux VMs;
Apptainer is a Linux route. No device/display/port arguments are required.
The Testing section below lists the combinations verified for this version.

### Command Mode

Use `taf-jcvi jcvi formats.fasta ...`: the module is an argument to JCVI, not an
executable. Bare `taf-jcvi formats.fasta` and `taf-jcvi -- formats.fasta` select
a nonexistent executable. The separator is for option-leading default-command
arguments such as `-- --help`. `taf-jcvi python script.py` and other packaged
commands retain automatic executable mode.

### Phytozome / JGI access

JCVI 1.6.12 uses the official JGI Data Portal REST API. Downloads require your
own authorized JGI session token and may be subject to organism-specific data-use
conditions. The app does not supply, persist or log credentials, accept terms for
you, or guarantee hosted-service availability. Inspect
`taf-jcvi jcvi apps.fetch phytozome --help` and follow JGI's current sign-in flow.
No authenticated JGI download is part of the packaging acceptance tests.
After authorized retrieval, import only snapshots whose license permits your
intended local/site sharing; do not put tokens in URLs, manifests or shell history.

### TAFFISH help

```sh
taf-jcvi-v1.6.12-r1 --help
```

The 124 lines of terminal help keep file loss warnings and recovery steps offline
alongside Docker, Podman and Apptainer commands for running JCVI and using
external data. Check [Output Notes](#output-notes) before choosing paths.

See this release on [TAFFISH Hub](https://taffish.github.io/en/apps/jcvi/1.6.12-r1/) for the original help and, where available, structured guides, parameters and command previews.

## Inputs and Outputs

### Inputs

| Input | Meaning | Notes |
| --- | --- | --- |
| FASTA/CDS/peptide | genome or gene sequences | Match nucleotide/protein mode. |
| BED/GFF3 | positions / annotation | Match IDs, assembly and coordinates. |
| BLAST tabular | twelve columns with numeric fields 3–12 | Check the field count, numeric values and coordinate ranges before conversion. |
| anchors / blocks / layout | comparative-genomics and plot inputs | Formats are action-specific. |
| OBO / references | optional reusable input | GO/SO have packaged defaults. Select other references explicitly. |

### Output Notes

**Changes in JCVI 1.6.12.** `compara.synteny layout` prints comma-separated
query sequence names in the new order. A trailing `-` marks a flip.
Supply the query and subject lists as arguments, each as one comma-separated
word. The subject list sets the reference. To arrange the subject instead,
swap both lists and the `--qbed` and `--sbed` paths. Omit the former
`--cpus` option for this action. Check all names against their BED files.
Inspect the order before using it in a plot. Sequences with no blocks
go last. For self-comparisons, `mcscan` now chains both directions
independently and reports the original block numbers with `--trackids`.

**Use one sequence per track in `graphics.synteny`.** Give each track at least
six comma-separated fields (x, y, rotation, horizontal alignment, vertical
alignment and color). Edges use zero-based track numbers. Check the line
in the diagnostic if a track or edge is invalid.

With several sequence IDs on a track and no track label, the six-field
example failed at `replace` on `None` and exited 1 without a PDF.
Using one sequence per track restored the plot. Adding a ratio of 1
in field 7 and a track label in field 8 also produced a PDF for the
multi-sequence test. We did not verify that this plot represented every
sequence correctly. Check the sequence IDs, positions and labels against
the inputs.

For `formats.gff format`, use `%2C`
for a literal comma within a GFF3 value and commas between values.
For a multi-value tag such as `Ontology_term`, commas in an
`--add_attribute` table separate values. Check those fields after writing.

Run in a new writable directory. Actions may create indexes beside inputs,
reuse existing products or overwrite named outputs. Copy references from
read-only storage into work when sidecar writes are needed. Avoid whitespace
and shell metacharacters in JCVI workflow paths: upstream integration helpers
construct shell commands. Matplotlib uses Agg and its ordinary user cache or
writable temporary fallback; caches are not persistent reference data.

**Protect files that JCVI can open before it finishes checking the inputs.**
Keep backups outside the work directory and use separate, unused paths
for inputs, outputs and side files. Check the exit status, diagnostics and
contents before replacing any earlier result. If JCVI has overwritten an
input, restore a copy from backup before retrying.

- `compara.synteny mcscan` rejects `--ascii` with `--mergetandem`.
  With `--trackids -o blocks.txt`, that conflict emptied
  `blocks.txt.tracks` before the check. The old `blocks.txt` stayed intact.
  Choose one mode. Each worked separately. Check both files.
- `annotation.stats genestats` can fail while rebuilding the sizes table
  if an mRNA has the `--groupby` attribute. Both `--groupby ID` and the
  default with `conf_class=alpha` hit a list-to-text error. Both wrote
  `genes.gff3.db`, left `genes.gff3.transcript.sizes` empty and kept
  the old report. One test truncated an older sizes table. Use fresh
  input copies without cached files. A key missing from every mRNA
  produced a single `all` group. Use this only for ungrouped totals.
  Check the group column and report before relying on either.
- `formats.fasta format --ids` writes an ID conversion table to a
  literal path, even for `--ids stdout`. It can overwrite an old map.
  **Keep the map separate from both FASTA files.** When the map named
  the input directly or through a symlink, JCVI emptied the input and
  the output FASTA and exited 0. Using one new path for both outputs
  left only FASTA at exit 0, despite the message that JCVI wrote the
  table. Check any file passed to `--switch` before running. A missing
  file left a new, empty map and no output FASTA (exit 1). Use distinct
  new paths and verify the map against the original and final IDs.
- `formats.fasta fromtab` reads a two-column table. `formats.fasta uniq` reads FASTA.
  **Use a new plain FASTA path as argument 2.** Repeating the first path emptied the
  input at exit 0 in both tests. For `fromtab`, `stdout` streamed FASTA and `-` failed (exit 1).
  With an existing `.gz` path as argument 2, `fromtab` replaced the text marker there
  with an empty gzip stream before a `TypeError` (exit 1). Separate plain files preserved
  the inputs. Check IDs, sequences and record counts before compressing the output.
- `formats.fasta some` takes an input FASTA, a list of names and an
  output FASTA, in that order. Reusing either of the first two paths
  for the third emptied that input at exit 0. A new path preserved
  both inputs and returned the requested record. Check IDs and counts.
- `formats.fasta filter` can empty its input and exit 0 if `--outfile`
  (`-o`) names that file. Write to a new path and verify the records
  against the requested size cutoff. With an existing `.gz` path,
  `--outfile` replaced its contents with an empty gzip stream before
  a `TypeError` (exit 1). Use plain text and compress after checking.
- `formats.fasta trim` with the same first and second paths left both
  the input FASTA and its `.qual` file empty at exit 0. Use distinct
  stems and reserve both quality file paths. Even with a fresh output,
  the test with no initial quality file wrote `in.qual` beside `in.fa`
  and `fresh.qual` beside `fresh.fa`. Check the warnings, record IDs
  and number of quality values per sequence.
- `formats.fasta summary --ids` opens a nonempty value as a literal
  filename. Even `stdout` was overwritten. An empty value disables the list.
  When `--ids` named the input, JCVI emptied it and exited 1 without
  writing the report. When `--outfile` (`-o`) named the input instead,
  the report replaced that input and JCVI exited 0.
  **Use two distinct, unused paths for `--ids` and `--outfile`.** Avoid
  aliases to each other or to any input. In a separate test, sharing one new path
  mixed the ID list into the report at exit 0. The ID `r2` and a newline
  replaced the first three characters of `Seqid`. The input stayed intact.
  Rerun with separate files and check the report header, rows and totals.
  Check that the ID list contains sequences with more than 50% Ns.
  Exactly 50% was excluded. Use a plain report path. With an existing
  `.gz` path, `--outfile` replaced its contents with an empty gzip stream
  and raised `TypeError` (exit 1). JCVI had already written the `--ids`
  list. Verify both files before compressing the report separately.
- `formats.fasta extract` can exit 0 after replacing an existing
  `--outfile` with an empty file when the query ID is missing.
  With `--bed`, JCVI looks up FASTA IDs from column 4. When all IDs
  were missing, the output was empty. One missing ID out of two left
  just one record, also at exit 0. Correct the IDs and rerun to a fresh
  path separate from all inputs. Check standard error, output IDs and
  record counts against the request. Both records returned after correction.
- `formats.base append` adds a column. **Keep the output separate
  from the input.** Pointing `--outfile` (`-o`) at the input emptied
  the file before JCVI read a row. Both the native command and wrapper
  exited 0 in silence. Avoid aliases, including links to the same file.
  With a file or `-` for supplied standard input, the default standard
  output preserved the rows and added the expected column. Using
  `--outfile` with an existing `.gz` or `.bz2` path replaced its contents
  with an empty gzip or bzip2 stream before a `TypeError` (exit 1).
  Use a new plain file, check each row and the added column against
  a backup, then compress separately.
- `formats.agp format` opened the second path for writing before a
  `TypeError` on a non-gap row without `--switchcomponent` (exit 1).
  It emptied an existing output or, if both paths were the same, the
  AGP input itself. For an intended ID change, use a valid mapping and
  a new output path. Our test changed the component from `e1` to `e2`
  and preserved the input. Check all component IDs. Avoid this action
  for a simple copy.
- `formats.agp build` normally writes FASTA to the third path. It overwrote
  an existing file there, even the AGP input when paths 1 and 3 matched
  (exit 0). **For FASTA, omit `--newagp`.** With `in.agp` and `--newagp`,
  JCVI wrote `in.trimmed.agp` and created an empty file at the new FASTA
  path despite logging a successful write (exit 0). Move any old
  `in.trimmed.agp` aside first. Check the derived AGP. Fields 2–4 were
  zero in our all-N test. The all-A control kept the original row.
  Without the flag, a new third path separate from both inputs held
  the expected FASTA. Check its identifiers and lengths.
- `compara.synteny screen` writes filtered blocks to the second path.
  With no blocks selected, it emptied an old output or the original
  anchors file if both paths were the same. Both calls exited 0.
  **A new output path protects the input.** The new file was still
  empty with the same filters. Check the before and after counts in
  the log and compare the output with the intended selection. When
  the filters admitted the test block, the new file contained it.
- `formats.bed sizes` can skip an existing `.sizes` file and exit 0.
  JCVI replaces the last suffix of the input path with `.sizes`.
  For `regions.bed`, the old `regions.sizes` stayed unchanged. With a
  fresh path, a malformed row left an empty file on exit 1. Set aside
  even an empty result before retrying. Verify the input, exit status
  and maximum end coordinate per sequence against the new table.
- `formats.bed sort` without `--inplace` or `--num` can exit 0 without
  creating the requested output if the input path contains `.sorted.`.
  A nonempty output at least as recent as the input can stay unchanged.
  An older output was overwritten. Rename the input copy, use a fresh
  destination and verify the row count and order.
- `formats.gff format` rejects `--chaindup` with either `--unique` or
  `--type`. Also choose at most one of `--copy_id_attr_to_name` and
  `--invent_name_attr`. All three conflicts left the existing output
  intact. Removing one conflicting option allowed writing. Check the
  resulting fields, especially if using `--type`, which can change them.

Check [histogram files and R diagnostics](#histogram-files-and-r-diagnostics)
before using a plot.

**Check BLAST tables before converting them.** Upstream `formats.blast bed`
can return exit code 0 for a two-column row and write coordinates `-1` to
`0`. A nonnumeric score can become zero. The `formats.blast summary` action
can reject the same short row. Validate each record against the input format,
correct invalid rows at the source and rerun in a fresh directory. Check
the resulting identifiers, coordinates, directions and scores. The Cython
BED writer rounds scores to two significant digits. Keep original tables
and work on copies because `formats.blast best` sorts the input in place by
default.

### Links and standard input

**Check both paths on every row before using `apps.softlink link`.**
Keep backups elsewhere and choose unused names in a fresh directory.
JCVI resolves a relative source (first field) from the directory
containing the resolved list file. A relative destination (second field)
starts in the working directory or `--dir`, which JCVI may create.
Check absolute paths and parent references separately. A fresh work
directory alone cannot protect destinations outside it.

JCVI unlinks an existing regular file or symlink before creating the
new link. It makes changes one row at a time. In native and wrapped
tests, a single row replaced a regular file with a link on exit 0.
A bad second row caused exit 1 and left the replacement in place.
Choosing a fresh name preserved the original. Inspect every destination
after an error and restore lost files from backup.

**Keep input disconnected when asking for help.** In `apps.softlink`,
`link` and `touch` printed help. With empty input, `cp --help` and
`size --help` both exited 0 with neither output nor a diagnostic.
The [1.6.12 source](https://github.com/tanghaibao/jcvi/blob/v1.6.12/src/jcvi/apps/softlink.py)
shows that these two actions read standard input even with `--help`.
An open stream can keep them waiting. The file operations below
were checked in source only.

- `cp` can create a symlink in the current directory under the basename
  of an existing input path. It skips an existing regular destination.
- `size` reports link target sizes on standard error. It writes no files.
- During ordinary use, `touch` unlinks and recreates the live symlinks
  listed on standard input. It skips regular files and broken links.
- `clean` removes every symlink in the working directory, including
  broken ones. It leaves regular files and the linked objects in place.

### Directories and shared prefixes

**Work on disposable input copies in a new, empty private directory.**
Back up originals and previous results outside the writable area.
Check derived names, including names from lists and file contents.
Keep configuration and work paths private and use fresh prefixes.
If a shared tree is writable, avoid the affected action. The following
risks come from the [1.6.12 source](https://github.com/tanghaibao/jcvi/tree/v1.6.12/src/jcvi).
We did not run these deletion paths. Recursive replacement removes
a directory and its contents before later steps can fail.

- `compara.ks calc` can recursively remove `2YN.t`, `2YN.dN`,
  `2YN.dS`, `rst`, `rub`, `rst1` and `syn_analysis` **in the current
  directory** at the end of processing, even if the loop found no
  complete pair. The cleanup uses these bare names even when
  `--workdir` points elsewhere. Isolate both locations.
- `variation.str lobstr` was unreachable here because `variation.str`
  failed to import `pyfasta`. In an environment that gets past import
  and earlier work, default final cleanup can remove **the supplied
  local BAM itself**, the last makefile and matching `*.bai` and
  `*.stats` files in the working directory. A fresh directory alone
  cannot protect an original passed by absolute path. Use only copies.
  Simulation and an early return for an existing remote result bypass
  that final cleanup. `--nocleanup` disables it. The default chromosome
  list expression can also fail earlier on Python 3.
- `assembly.automaton` can replace a directory named from a complete
  input group when creating links. `allpathsX` does this before its
  update check. `correctX` and `soapX` first require their imports and
  a positive update check. When `prepare` reuses an existing metadata
  list, the linking branch can replace existing symlinks. A positive
  `--first` takes a separate file-writing branch.
- `assembly.hic movie` can replace `STEM-movie` after initial file
  reads, before making frames. The stem is the first input's basename
  with its final suffix removed.
- `assembly.postprocess overlap` can replace `PREFIX.closure` when
  its update check calls for rebuilding, for example when the
  intermediate `.blast` file is newer. The prefix ends at the first
  dot in the first input path. `overlapbatch` writes per-record
  `.fasta` files and passes them to `overlap`. Protect `error.log`
  too. The final cleanup can remove that file or a directory of that
  name. `circular` calls a different helper and can overwrite and
  later remove `a.seq` and `b.seq`.
- `formats.genbank tofasta` and `getgenes` can overwrite
  `GenBank_accession_IDs.txt` for ID input, even alongside a local
  directory. When fetching by ID without a directory source, an
  existing `gb` directory can trigger recursive removal of `gb_old`
  and renaming of `gb` to `gb_old` before retrieval. Protect both
  directories and check output prefixes and record names. Even with
  `--nopep`, `getgenes` can truncate `.pep` files before cleaning up
  the last one. `formats.genbank gff` can overwrite same-stem
  `.fasta` and `.gff` files before conversion finishes.
- `variation.delly mito` can reuse existing files. Default cleanup
  after processing an item, including the `--svonly` branch, can
  remove files starting with either derived BAM name (typically
  `NAME.chrM.bam` and `NAME.chrM.realign.bam`). Keep matching names
  elsewhere. `--nocleanup` disables this deletion. Skipped items and
  the `--realignonly` return bypass it.
- `apps.phylo` stopped at the Gblocks prompt on end of input.
  If PATH lookup fails, even importing for help can rewrite `~/.jcvirc`
  when a stored or supplied directory gives a valid executable.
  If `apps.phylo build` gets past import and earlier work, the RAxML
  helper can remove `tree/work/raxml_work` after the subprocess returns,
  even with a missing result. The `--treefix` branch requires `--stree`
  and `--smap` and can later replace `tree/treefix`. Protect the
  configuration and both directories in the output tree.
- `annotation.train augustus` may recursively remove the selected
  species under the installation's writable `config/species`.
  If reached, `--autotrain` can remove that target again. Keep
  shared installations read-only.

## Technical Details

Release: `v1.6.12-r1` · [Package manifest](taffish.toml) · Image: `ghcr.io/taffish/jcvi:1.6.12-r1`

<details>
<summary>Package overview</summary>

`jcvi` packages [JCVI](https://github.com/tanghaibao/jcvi) for TAFFISH.

Package identity:

- name / command / kind: `jcvi` / `taf-jcvi` / `tool`
- version: `1.6.12-r1`; image: `ghcr.io/taffish/jcvi:1.6.12-r1`
- packaging license: Apache-2.0; actual upstream LICENSE: BSD-2-Clause
- upstream: [v1.6.12](https://github.com/tanghaibao/jcvi/tree/v1.6.12),
  commit `4379b481e62e70efbf8aa14853b247d5b79d0cef`

</details>

<details>
<summary>What This App Packages</summary>

The complete JCVI Python distribution is compiled from the checksum-pinned
1.6.12 PyPI source archive, including its Cython extensions. This version revises
layout ordering, self-comparisons and GFF3 attributes. See [Output Notes](#output-notes)
for changed inputs and outputs. In Python, use `jcvi.formats.blast.Blast`
for file iteration. Upstream removed the old `jcvi.formats.cblast.Blast`
iterator in 1.6.10. The package preserves the upstream analysis algorithms. For GO/SO,
a packaging change in `load_GODag` selects a local file or the fixed read-only
copy described in [Data and Databases](#data-and-databases).

The wrapper retains the upstream dispatcher and automatic executable mode.
Its only initialization is backend-specific user identity and optional
verified resource mounts. The separate resource installer supplies immutable
identities, checksums, atomic promotion and administrator-once sharing missing
from the upstream download helpers.

</details>

<details>
<summary>Scope</summary>

This app supports:

- local FASTA/BED/GFF preparation and the packaged JCVI Python API;
- default LAST-based MCscan ortholog, anchor, liftover and local synteny paths;
- headless PDF/PNG/SVG graphics, including the 1.6.7 chromosome clipping fixes;
- Grabseeds classic filters and optional SAM ViT-H CPU segmentation;
- explicitly selected reusable FASTA/GFF3/OBO members and a fixed SAM checkpoint.

This app does not:

- promise every external program invoked by a specialized JCVI module;
- include a production reference, trained model or complete database family;
- provide an interactive desktop, GPU service or hosted web application;
- repair legacy external web services or supply account credentials.

</details>

<details>
<summary>Container Contents</summary>

- JCVI and its declared Python dependency graph in Python 3.12;
- LAST and BLAST+ for core sequence alignment;
- BEDTools, EMBOSS, Samtools, bgzip/tabix for interval/sequence operations;
- ImageMagick/Wand, libmagic, Graphviz, Tesseract and R/ggplot2 for graphics;
- Segment Anything at commit `dca509fe793f601edb92606367a655c15ac00fdf`,
  PyTorch 2.8.0 CPU and torchvision 0.23.0 (official architecture-specific wheels);
- fixed, read-only GO and SO vocabulary files with [source notices](docker/ONTOLOGY.txt)
- `jcvi-resources`: explicit, verified single-member installation.

The base image is digest-pinned. Runtime versions are constrained in
`docker/constraints.txt`; actual per-architecture pip install reports (URLs and
artifact hashes), freezes, Debian inventories, source archive, LICENSE and
CITATION remain under `/opt/jcvi/share/`. Debian packages and isolated
build-backend tooling are resolved during build; this is not a claim of
bit-for-bit reproducible image rebuilds. Pinned files can also disappear from
upstream hosting. Biopython is fixed at 1.85 because JCVI still imports
`Bio.Emboss.Applications` and `Bio.Phylo.Applications`, absent in 1.88;
no upstream analysis code is changed.
The image supplies `LOGNAME=taffish` and `USER=taffish` as display-name defaults
for arbitrary numeric UIDs without a passwd entry. They do not change UID/GID
or permissions and are not a real contact address or account credential.

Build caches, Python test suites, static archives and PyTorch C++ headers/CMake/
protoc are excluded. SAM uses eager CPU inference; this is not a C++ extension
development or `torch.compile` environment. Runtime libraries, `torch_shm_manager`,
licenses and EMBOSS reference/index data are retained.

</details>

<details>
<summary>Boundaries</summary>

SAM is included as the CPU library used by JCVI, not as the separate SAM React
demo, ONNX deployment or hosted service. No GPU capability is claimed. JCVI's
default Grabseeds method remains classic `canny`; SAM requires explicit selection.

All shipped modules remain present, but presence is not complete functional
coverage. Specialized Kent/BLAT, BWA/Bowtie2, minimap2, MUMmer, GMAP, CD-HIT,
MUSCLE, Gblocks, RAxML, MAKER, PASA and AUGUSTUS integrations are not bundled or fully tested.
The earlier Gblocks bytes/text decoding change is checked with controlled output;
this is not an execution of an external Gblocks installation. Debian main for the
selected base does not provide that optional executable; no non-free binary or
new external phylogeny stack has been added.
Use separate tools/workflow images; host PATH is not a fallback. Default MCscan
LAST is included; optional DIAMOND is not.

Official JCVI extras, entry points and wiki companions were audited: MCscan,
ALLMAPS and GRABSEEDS are CLI/static graphics. ETE4's optional visualization
interface is not called as a JCVI service; wga2ribbon exports files for the
separate Ribbon viewer. There is no JCVI GUI/noVNC/GPU interface to expose.
Legacy `utils.taxonomy` remote iTOL helpers reference obsolete Python-2 web
clients/endpoints; retained source is not a supported browser service.
Likewise optional `formats.gff gb` (BCBio), STR (`pyfasta`/legacy `vcf`) and
read phasing (`vcf`) are not part of the declared local FASTA/BED/MCscan contract.

The optional mysql-connector LDAP/SASL plugin is omitted on both platforms for
parity: the pinned 8.4.0 arm64 wheel depends on obsolete libcrypto.so.10.
Standard mysql.connector/genomepy imports remain tested; corporate LDAP/SASL
authentication is outside the declared local workflows.

</details>

<details>
<summary>Testing</summary>

Docker reports local image sizes of 2,387,584,631 bytes on amd64 and
2,252,356,480 bytes on arm64. Each includes both ontology files (33,285,876
bytes combined) and the CPU SAM runtime. The optional 2,564,550,879-byte
model is external. The native Linux SIF comes from the tested amd64 image
archive. Registry transfer sizes can differ.

Local packaging checks passed on both native targets.

| Container platform | Backends tested |
| --- | --- |
| Linux amd64 | Docker, rootless Podman and ordinary-user Apptainer |
| Linux arm64 on Apple silicon | Docker and rootless Podman in Linux VMs |

The Dockerfile runs lightweight identity and FASTA checks. The full offline
suite checks 22 commands and runs nine smoke tests in fresh containers. It
covers dependencies, module help, BLAST parsers, GO/SO selection, FASTA/BED,
LAST, MCscan, plotting, five clipping regressions, R, Graphviz, Wand, Samtools,
EMBOSS, BLAST+, resource integrity and a small SAM CPU test with torchvision NMS.
Separate wrapper tests exercise real file mounts, download recovery, individual
ontology overrides and full CPU inference with the official ViT-H checkpoint.

These checks establish packaging behavior. On the synthetic test image, SAM
reported six inner highlights measuring 45 by 29 pixels, even though the
outer ellipses were much larger. Inspect masks and calibration before drawing
scientific conclusions. Some plots may log font substitutions.

</details>

## Troubleshooting

- Module name is reported missing: put the `jcvi` executable first.
- Read-only index/cache error: choose writable work/scratch; never chmod a SIF.
- Reference rejected: verify identity, inventory and permissions; never rename
  a catalog unit to impersonate another assembly.
- Missing TeX/aligner/cloud credential: use the documented headless `--notex`
  path or a separately provisioned integration.

### Histogram files and R diagnostics

**Move any existing `Rplots.pdf` out of the working directory.**
In both native and wrapped runs, `graphics.histogram` deleted that file
after calling R, even when R failed. Source inspection shows that cleanup
can also remove a directory of that name and its contents. Other calls
that reach the same helper include `apps.r rdotplot`, `graphics.assembly A50`
(even when reusing `A50.rplot`), `annotation.stats histogram` and
`compara.ks gc3 --plot`. These other calls were checked in source only.

**Protect the combined table.** Multi-file plots first open it for writing
in the working directory. JCVI joins the part of each basename before the
first dot with underscores. With `numbers.txt` and `more.txt`, omitting
`--vmax` replaced an existing `numbers_more` with a header, then caused a
`TypeError` and exit 1. This stopped before R, leaving `Rplots.pdf` intact
and producing no plot.

**Check standard error and count the observations even after exit 0.**
With 11 values per file from 0 to 10, `--bins 4` and `--vmin 0 --vmax 10`,
both native and wrapped calls wrote the full table and a PDF. Neither
combined plot represented all 11 observations in each group.

| Plot | R diagnostics | Sum of plotted counts per group |
| --- | --- | --- |
| Default | Ignored bin width, dropped two rows and halted with a `ggplot_add` error | 10 |
| `--facet` | Reported four dropped rows and finished | 7 |

Discard these plots. Check your data range, table, bins and counts against
the input. In two text checks, each input file contained the integers 0 to
10 once each. Both calls printed counts to standard error and left the
working files untouched. Each row below totals 11 per file.

| Text options | Counts per file |
| --- | --- |
| `--bins 4 --ascii` with neither bound specified | 3, 2, 3, 3 |
| `--bins 4 --ascii --vmin 0 --vmax 10` | 3, 3, 3, 2 |

The bin widths differed even though the range looked the same. Record
the bounds you used and check the PDF counts independently.
If separate plots suit your purpose, try one file at a time.
A linear plot of `numbers.txt` wrote `numbers.txt.pdf` even with
`--format png`. Its counts totaled 11. For pre-counted data, `--quick`
wrote `numbers.pdf`. Adding `--noprintstats` hid the summary statistics.

### Grabseeds image options

Avoid `--watershed` with `graphics.grabseeds seeds` in this image.
With the default filter (`canny`), both JCVI and the wrapper exited 1 on
Linux amd64 with Docker. JCVI passes `indices=False` to `peak_local_max`,
which rejects that argument in scikit-image 0.26.0. In this test the only
new file in the work directory was a resized JPEG. There was no PDF or TSV.

Omitting `--watershed` produced both files with or without `--edges`.
This changes how JCVI separates touching objects. Use that method only if
it suits your data. Keep the originals, run on copies in a fresh directory
and check the exit status, plot and table before using the results.

Source inspection alone shows that `batchseeds` and `calibrate` can pass
trailing options to `seeds`. Avoid forwarding `--watershed` there too.
Before processing any images, `batchseeds` opens `<folder>-output.tsv`
for writing and writes the header. This can truncate an existing summary
even if processing fails. Back up previous results and use a new folder name.

### When help runs the action

**Never try `--help` for `projects.pineapple agp`, `check` or `breakpoints`
in a real work directory.** These actions ignore the help request and
start work. Consult the [1.6.12 source](https://github.com/tanghaibao/jcvi/blob/v1.6.12/src/jcvi/projects/pineapple.py#L374-L435).
All three exited 1 in an empty directory. With the files present, `agp`
ran and exited 0 even with `--help`.

| Action | Files read in the working directory |
| --- | --- |
| `agp` | `assembly-order.txt`, then `SCAFFOLD-SPLIT.fasta` or its cached lengths |
| `check` | `assembly-order.txt`, then `chimeric-scaffolds.txt` |
| `breakpoints` | `chimeric-scaffolds.txt` |

`agp` requires the FASTA even with cached lengths. It tries to rebuild
`SCAFFOLD-SPLIT.fasta.sizes` when that file is missing, empty or older
than the FASTA. This can truncate the file or overwrite a link target.
A nonempty file at least as recent as the FASTA can supply stale lengths.
One such file gave length 17 for a sequence of length 4.

Keep backups outside the work area. Run only on copies in a new private
directory. Leave out old length files and links. Moving the stale file
aside restored length 4. Verify the lengths and printed coordinates
against the FASTA. Restore any overwritten file or link target from backup.

### Action help and menus

See [When help runs the action](#when-help-runs-the-action) before
requesting help for `projects.pineapple`.

The following checks used JCVI 1.6.12 on Linux amd64 with Docker in a
fresh directory, with standard input closed. The table lists module and
action names after `jcvi`. An entry in a menu alone tells you little about
whether you can use it.

| What happens with `--help` | Affected commands or modules |
| --- | --- |
| Formatting the usage line fails on a percent sign (16 actions) | `annotation.stats summary`, `apps.base less`, `apps.bwa batch`, `assembly.gaps sizes`, `assembly.postprocess screen`, `assembly.postprocess build`, `compara.catalog tandem`, `formats.agp summary`, `formats.bed random`, `formats.bed pairs`, `formats.blast summary`, `formats.blast covfilter`, `formats.blast rbbh`, `formats.blast pairs`, `formats.fastq guessoffset`, `formats.sam pairs` |
| Formatting an option description fails on a percent sign (2 actions) | `formats.blast completeness`, `projects.tgbs mstmap` |
| The menu points to a missing handler and dispatch raises `KeyError` (6 actions) | `annotation.maker longest`, `apps.base mergecsv`, `assembly.allpaths log`, `assembly.coverage posmap`, `assembly.gaps estimate`, `assembly.patch bambus` |
| Import fails because an extra Python module is missing (7 modules) | `formats.html` and `utils.taxonomy` need `BeautifulSoup`. `formats.vcf` and `variation.impute` need `pyliftover`. `variation.str` and `projects.str` need `pyfasta`. `projects.misc` needs `sklearn`. |
| Import asks for the Gblocks directory and fails at end of input | `apps.phylo` |

**Eight more actions fail inside their handlers.** The parent module can
load, but each action imports a missing package before handling `--help`
and exits 1. Skip these actions in this image or verify the required
packages in a separate environment. The table gives the first missing
import for each action. The Graphviz executable `dot` cannot supply the
Python package `pygraphviz`.

| Action | Missing import |
| --- | --- |
| `assembly.kmer bin`, `assembly.kmer bincount`, `assembly.kmer count` | `bitarray` |
| `compara.reconstruct adjgraph` | `pygraphviz` |
| `formats.excel csv` | `xlrd` |
| `formats.excel fromcsv` | `xlwt` |
| `projects.synfind venn` | `matplotlib_venn` |
| `variation.delly mitocompile` | `pyliftover` via `formats.vcf` |

`utils.aws ip --help` printed usage on standard output and exited 1
with empty standard error. Read the text before interpreting the status.
This check did not test service access.

See [Links and standard input](#links-and-standard-input) before
requesting help for `apps.softlink cp` or `size`, and
[Directories and shared prefixes](#directories-and-shared-prefixes)
for `apps.phylo` configuration writes.

For the 18 formatting failures, consult the matching
[1.6.12 source](https://github.com/tanghaibao/jcvi/tree/v1.6.12/src/jcvi)
and tested examples. Check real output separately. For example,
`formats.blast summary --help` failed, yet the action with `--tabular`
reported counts for valid 12-column data. It rejected a two-column row
and succeeded after correction. See [Output Notes](#output-notes) for
the different outcome with `formats.blast bed`.

Skip the six actions without handlers. Adding packages cannot supply the
missing code. For the import and path failures, use a separately tested
environment with the required Python modules or a configured Gblocks path.
Host PATH does not provide these inside the image. These checks identified
the first obstacle only. They did not exercise the specialized tasks.

The `apps.biomart` menu and `apps.biomart bed --help` print two legacy Python
doctest failures before showing their text. The examples use
`urllib.urlencode` and old `print` syntax. The menu exited 1 and the action
help exited 0. Verify service access and results separately. Neither exit
code establishes the status of the remote service.

## License and Citation

TAFFISH packaging: `Apache-2.0`.

Upstream license information: BSD-2-Clause.

TAFFISH packaging and original helpers: Apache-2.0. Actual upstream 1.6.12 LICENSE
is BSD-2-Clause; upstream pyproject metadata says BSD-3-Clause. The actual text
is preserved in [the source-tree notice](docker/licenses/jcvi-BSD-2-Clause.txt)
alongside the unmodified upstream graphics test, and in the image; the metadata
discrepancy is recorded, not silently replaced. Dependencies
retain their own notices. Cite [Tang et al., JCVI, iMeta 2024](https://doi.org/10.1002/imt2.211);
the original checksum-pinned CITATION.cff is included. It identifies the article. Use the pinned release and installed version to identify the software.

SAM code and model are Apache-2.0, not subject to the separate SA-1B dataset
license. The pinned SAM LICENSE and README are preserved under `/opt/jcvi/share/`.
For SAM use, also cite [Kirillov et al., Segment Anything, ICCV 2023](https://arxiv.org/abs/2304.02643).

### Ontology credits

The Gene Ontology Consortium and the Sequence Ontology project and their
contributors provide the unmodified vocabulary files. Their terms apply
separately. The files come without warranties and imply no endorsement.

- [GO](https://release.geneontology.org/2026-08-05/ontology/go-basic.obo) uses
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode). Report
  release 2026-08-05 and [its DOI](https://doi.org/10.5281/zenodo.21844811).
  Cite [Ashburner et al.](https://doi.org/10.1038/75556) and
  [the Gene Ontology Consortium](https://doi.org/10.1093/nar/gkaf1292).
- [SO](https://raw.githubusercontent.com/The-Sequence-Ontology/SO-Ontologies/4340c143bac3578bba0c013d02e8c5f0e51ad14a/Ontology_Files/so.obo)
  has two project statements. Its LICENSE states [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode)
  and its README states [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/legalcode).
  See [both notices](docker/ONTOLOGY.txt) and cite [Eilbeck et al.](https://doi.org/10.1186/gb-2005-6-5-r44).

### Citing TAFFISH

Han K et al. [TAFFISH: shell-native command-level reproducibility for bioinformatics](https://doi.org/10.1093/bioinformatics/btag825). *Bioinformatics*. 2026;42(12):btag825.
