Usage: jcvi 1.6.10-r1    Prepare files, find collinear genes and plot (no GPU, display or port).
  taf-jcvi --help       This task-oriented help.
  taf-jcvi --version    Wrapper identity.
  taf-jcvi -- --help    Upstream help.
  Include "jcvi" before modules. Bare "formats.fasta" fails. Avoid spaces and shell metacharacters.
  taf-jcvi jcvi formats.fasta summary assembly.fa
  taf-jcvi jcvi formats.fasta ids assembly.fa -o ids.txt
  taf-jcvi jcvi formats.gff summary genes.gff3
  taf-jcvi jcvi compara.catalog ortholog species_a species_b --cpus=4 --notex
  taf-jcvi jcvi compara.synteny mcscan species_a.bed species_a.species_b.anchors --iter=1 -o blocks.txt
  taf-jcvi jcvi graphics.synteny blocks merged.bed blocks.layout --notex
  Match FASTA, BED/GFF, anchors and layouts by assembly, chromosomes, coordinates and BED/CDS IDs.
  "ortholog a b" needs local a.cds, b.cds, a.bed and b.bed. Expect .last, .anchors, .lifted.anchors.
  Where supported, --cpus=N limits threads, -o FILE sets output and --notex uses native text.
  In graphics.synteny, --genelabels=ID labels genes. --genelabelsize=0 hides them. Check the PDF.
Back up data elsewhere. Use copies in a fresh, empty private folder. JCVI can reuse old indexes.
  formats.base append and formats.fasta ids can empty input and exit 0 if --outfile (-o) names it.
  Avoid aliases. Use fresh plain files. Check new columns or IDs against the originals. For ids with
  --description, .gz became empty gzip on error. Avoid .bz2 too (binary mode). Compress separately.
  formats.fasta summary --ids overwrites literal paths, even "stdout". Use a new path. An empty
  value skips the list. Check for over 50% Ns. formats.blast best sorts in place by default.
  formats.blast bed can exit 0 with -1 to 0 for two columns or 0 for a bad score. Validate all 12
  fields, numbers and ranges. Fix and recheck BED. Scores use two significant digits.
  formats.bed sort without --num or --inplace may skip .sorted. inputs or keep nonempty output as
  new as input or newer (exit 0). Older files risk overwrite. Rename copies. Verify rows and order.
  formats.bed sizes skips old .sizes. Bad rows can leave it empty on error. Check each maximum end.
  compara.synteny mcscan rejects --ascii with --mergetandem. With --trackids -o FILE the
  conflict emptied FILE.tracks but left FILE intact. Pick one mode. Protect and check both files.
  annotation.stats genestats can fail if an mRNA has the --groupby key (ID or default conf_class).
  It wrote GFF.db, truncated GFF.transcript.sizes and kept the old report. Avoid cached files.
  A key missing from all mRNAs gave ungrouped "all" only. Check the sizes and report.
  graphics.landscape heatmap needs --window divisible by --shift. It can reorder BED inputs
  even on failure. Short spans may leave side files but no plot. Retry on copies. Check the plot.
  graphics.align demo fails without Ecoli.silico. Supply it in the work directory and retry.
apps.softlink link may unlink the second path (file or link) first. Later errors leave changes.
  Check rows and use new names. link and touch showed help. cp and size read stdin even with --help.
  Empty stdin gave silent exit 0. Keep it closed. Source shows cp can link at free local basenames.
  size uses stderr. touch relinks live stdin links. clean removes all local links, even broken ones.
Source review - isolate work. compara.ks calc can erase rst and syn_analysis here despite --workdir.
  variation.str lobstr (import failed) could delete the input BAM, *.bai and *.stats. Use copies.
  assembly.automaton allpathsX, correctX and soapX can erase group folders when creating links.
  assembly.hic movie may replace STEM-movie after early reads. assembly.postprocess overlap and
  overlapbatch may erase PREFIX.closure on update and error.log later. See README for details.
  formats.genbank tofasta and getgenes with IDs only can erase gb_old then rename an existing gb.
  variation.delly mito may delete files by two BAM prefixes, even with --svonly. See --nocleanup.
  apps.phylo build may clear tree/treefix or tree/work/raxml_work. Import may rewrite ~/.jcvirc.
  annotation.train augustus can erase a writable config/species target and repeat with --autotrain.
Offline GO 2026-08-05 and SO 2026-08-07 - local go-basic.obo and so.obo override independently.
  Check logged paths for bad files. Move aside to reset. Save versions and SHA256. Credits via
  taf-jcvi cat /opt/jcvi/share/ontology/NOTICE.txt
  formats.gff format --verifySO=verify -o FILE kept FILE on SO decode error. Missing terms may leave
  partial output. Use new FILE and compatible SO. Check exit 0, rows and fields. Avoid --chaindup
  with --unique or --type and --copy_id_attr_to_name with --invent_name_attr. Conflicts kept FILE.
graphics.histogram multi-file plots truncate a table (basenames before first dots joined with _).
  No --vmax left a header, no PDF (exit 1). On 0-10, --bins 4 --vmin 0 --vmax 10 undercounted
  with and without --facet (exit 0). R halted without it. Check stderr, table and PDF. --ascii
  left files intact, counts on stderr. One linear plot gave INPUT.pdf with --format png. --quick
  --noprintstats hid stats. JCVI deleted Rplots.pdf after R. Save it. Code shows risk for folders,
  apps.r rdotplot, graphics.assembly A50, annotation.stats histogram and compara.ks gc3 --plot.
CPU CLI and static PDF/PNG/SVG. macOS uses Docker/Podman VMs. Apptainer requires native Linux.
  Docker:    TAFFISH_CONTAINER_BACKEND=docker taf-jcvi jcvi formats.fasta summary assembly.fa
  Podman:    TAFFISH_CONTAINER_BACKEND=podman taf-jcvi jcvi formats.fasta summary assembly.fa
  Apptainer: TAFFISH_CONTAINER_BACKEND=apptainer taf-jcvi jcvi formats.fasta summary assembly.fa
Optional install (one reference or model, no default). Pick one backend. --dry-run for source/space.
  taf-jcvi jcvi-resources list
  base="${TAFFISH_USER_HOME:-$HOME/.local/share/taffish}/resources/jcvi"
  mkdir -p "$base"
  Docker:    TAFFISH_CONTAINER_BACKEND=docker TAFFISH_JCVI_RESOURCE_INSTALL_ROOT="$base" taf-jcvi jcvi-resources install --resource ensembl-r116-yeast-fasta --resource-root /resource-install
  Podman:    TAFFISH_CONTAINER_BACKEND=podman TAFFISH_JCVI_RESOURCE_INSTALL_ROOT="$base" taf-jcvi jcvi-resources install --resource ensembl-r116-yeast-fasta --resource-root /resource-install
  Apptainer: TAFFISH_CONTAINER_BACKEND=apptainer TAFFISH_JCVI_RESOURCE_INSTALL_ROOT="$base" taf-jcvi jcvi-resources install --resource ensembl-r116-yeast-fasta --resource-root /resource-install
  Yeast R64-1-1 GFF is separate. For SAM use sam-vit-h-4b8939 instead (2.6 GB, allow 8 GB free).
Reuse personal or administrator-installed resources (all backends)
  export TAFFISH_JCVI_RESOURCE_ID=ensembl-r116-yeast-fasta
  taf-jcvi jcvi-resources verify /jcvi-resource
  taf-jcvi cp /jcvi-resource/resource.data reference.fa
  taf-jcvi jcvi formats.fasta summary reference.fa
  Copy before writing indexes. Search order is personal, /usr/local/share/taffish/resources/jcvi/ID,
  then /opt/taffish/resources/jcvi/ID. The member mounts read-only. Auto-mount needs host Python 3.
  Set TAFFISH_JCVI_RESOURCE_PATH=/safe/path/to/ID or disable via TAFFISH_JCVI_RESOURCE_AUTO_MOUNT=0.
  Root links resolve physically. Bad units, member links or wrong IDs fail. Manual binds in README.
Grabseeds image options (install sam-vit-h-4b8939 first for optional SAM segmentation)
  export TAFFISH_JCVI_RESOURCE_ID=sam-vit-h-4b8939
  Docker:    TAFFISH_CONTAINER_BACKEND=docker taf-jcvi jcvi graphics.grabseeds seeds seeds.jpg --filter=sam --sam-checkpoint=/jcvi-resource/resource.data --notex --outdir=results -o seeds.tsv
  Podman:    TAFFISH_CONTAINER_BACKEND=podman taf-jcvi jcvi graphics.grabseeds seeds seeds.jpg --filter=sam --sam-checkpoint=/jcvi-resource/resource.data --notex --outdir=results -o seeds.tsv
  Apptainer: TAFFISH_CONTAINER_BACKEND=apptainer taf-jcvi jcvi graphics.grabseeds seeds seeds.jpg --filter=sam --sam-checkpoint=/jcvi-resource/resource.data --notex --outdir=results -o seeds.tsv
  CPU only. Allow 12 GB free RAM and minutes/image. Check masks and counts. SAM lacks plot data for
  --edges or --watershed. Avoid both. Model-free canny in graphics.grabseeds seeds with --watershed
  exited 1 natively and wrapped. peak_local_max rejects indices (scikit-image 0.26.0). A resized
  JPEG alone appeared. Skipping --watershed worked with or without --edges but changes the method.
  Verify exit, PDF and TSV. Source shows batchseeds and calibrate may pass --watershed. Avoid it.
  Back up <folder>-output.tsv. The batchseeds code may create or truncate it before the first image.
Action help - see "Action help and menus" in the 1.6.10-r1 README at https://github.com/taffish/jcvi
  taf-jcvi jcvi compara.catalog ortholog --help
  taf-jcvi jcvi-resources install --help
  Percent signs break --help for 18 actions including formats.blast summary. Its --tabular rejected
  two columns and passed with 12 valid fields. Skip six missing handlers such as apps.base mergecsv.
  Seven modules fail on import (formats.vcf needs pyliftover). apps.phylo asks for Gblocks and
  fails at EOF. Test dependencies and aligners separately. Host PATH cannot supply them.
  apps.biomart menu and bed --help print old Python doctest failures. Help may exit 0. Verify
  services separately. Fetches need network and rights. Phytozome needs a JGI token.
