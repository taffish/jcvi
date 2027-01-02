Usage: jcvi 1.6.12-r1    Prepare files, find collinear genes and plot (no GPU, display or port).
  taf-jcvi --help and taf-jcvi --version show wrapper info. Use taf-jcvi -- --help for JCVI.
  Include "jcvi" before modules. Bare "formats.fasta" fails. Avoid spaces and shell metacharacters.
  compara.synteny layout orders query IDs against subject IDs, both comma-separated. Drop --cpus. A final - marks a flip.
  graphics.synteny needs 6+ fields and zero-based track IDs. Use one sequence per track. An unlabeled multi-sequence
  track failed at replace on None (exit 1, no PDF). Ratio 1 in field 7 and labels in field 8 only confirmed PDF creation.
  Verify plotted IDs, positions and labels. --genelabels=ID labels genes. --genelabelsize=0 hides them.
  taf-jcvi jcvi formats.fasta summary assembly.fa
  taf-jcvi jcvi formats.fasta ids assembly.fa -o ids.txt
  taf-jcvi jcvi formats.gff summary genes.gff3
  taf-jcvi jcvi compara.catalog ortholog species_a species_b --cpus=4 --notex
  taf-jcvi jcvi compara.synteny mcscan species_a.bed species_a.species_b.anchors --iter=1 -o blocks.txt
  taf-jcvi jcvi graphics.synteny blocks merged.bed blocks.layout --notex
  Match assemblies, chromosomes, coordinates and BED/CDS IDs across files. -o FILE sets output. --notex uses native text.
  "ortholog a b" needs a.cds, b.cds, a.bed and b.bed. Expect .last, .anchors, .lifted.anchors. --cpus=N limits threads.
Back up originals elsewhere. Use copies in an empty private folder. Avoid old indexes and file aliases.
  Give each output its own unused path, separate from all inputs. Restore damaged files from backup.
  formats.base append and formats.fasta ids can empty input at exit 0 if --outfile (-o) names it.
  In these tests, JCVI replaced text in existing .gz files with empty gzip streams before TypeError (exit 1).
    --outfile in formats.base append, formats.fasta filter or formats.fasta summary (the --ids list was on disk)
    --outfile in formats.fasta ids --description (one or two inputs), or argument 2 in formats.fasta fromtab
  formats.base append --outfile also replaced a .bz2 file with an empty bzip2 stream before TypeError (exit 1).
  Avoid .bz2 for ids (binary mode in code). Check IDs, descriptions, rows and totals in new plain files, then compress.
  formats.fasta format --ids replaces old maps. Even "stdout" names a file here. Using the input or a symlink to it
  as the map emptied the input and output FASTA at exit 0. One path for both outputs left only FASTA at exit 0.
  If using --switch, check its file first. A missing file left a new empty ID map and no output FASTA (exit 1).
  Use separate new paths for the map and output FASTA. Check both sets of IDs against the map.
  formats.fasta fromtab and formats.fasta uniq emptied the input at exit 0 when argument 2 named it.
  For fromtab, "stdout" streams FASTA. "-" failed (exit 1). Use new plain files. Check IDs and counts, then compress.
  formats.fasta some takes a FASTA, a list and an output. Reusing either input as the third file can empty it at exit 0.
  formats.fasta filter can empty the input at exit 0 if --outfile (-o) names it. Check selected IDs and counts.
  formats.fasta trim with the input as argument 2 left both FASTA and .qual empty at exit 0. Use different stems.
  With no starting .qual, even a fresh output created .qual files for both stems. Check both files and the FASTA.
  formats.fasta summary --ids overwrites literal paths, even "stdout". An empty value skips the list.
  Using the input for --ids emptied it (exit 1). Using it for --outfile (-o) replaced it with the report (exit 0).
  Sharing one new path for both outputs mixed IDs into the header at exit 0. Choose two distinct new paths.
  Check the report header, totals and IDs with over 50% Ns.
  formats.fasta extract can empty an old --outfile at exit 0 for a missing ID. With --bed, unmatched IDs in
  column 4 can leave empty or partial results at exit 0. Fix IDs. Use a new file. Check stderr, IDs and counts.
  formats.agp format without --switchcomponent emptied the old output or same-path input before TypeError
  (exit 1) on a non-gap row. Use a new file and a valid mapping only for intended changes. Verify component IDs.
  formats.agp build normally writes FASTA to argument 3. It replaced the AGP in argument 1 or an old output at exit 0.
  With in.agp, --newagp wrote in.trimmed.agp and a new empty FASTA (exit 0). Check AGP fields 2-4 (0 in our all-N test).
  Set old side files aside. For FASTA, omit --newagp, use a separate new path and check IDs and lengths.
  compara.synteny screen with no matching blocks emptied an old output or the input if reused as argument 2
  (exit 0). A new path protects the input but can still give an empty file. Check filters and block counts.
  formats.blast best sorts in place by default.
  formats.blast bed can exit 0 with -1 to 0 for two columns or 0 for a bad score. Validate all 12 fields, numbers and ranges.
  Fix and recheck BED. Scores use two significant digits. formats.bed sort without --num or --inplace can skip .sorted.
  inputs or keep equally new or newer nonempty output (exit 0). Older files risk overwrite. Rename copies. Check row order.
  formats.bed sizes skips old .sizes. Bad rows may leave an empty file on error. Check each maximum end.
  compara.synteny mcscan rejects --ascii with --mergetandem. With --trackids -o FILE this emptied FILE.tracks
  and kept FILE. Pick one mode and verify both files. graphics.align demo fails without Ecoli.silico here. Supply it.
  annotation.stats genestats failed with --groupby ID or default conf_class on mRNA, wrote GFF.db, truncated
  GFF.transcript.sizes and kept the old report. Skip caches. A key absent from all mRNAs gave "all" only. Verify both files.
  graphics.landscape heatmap needs --window divisible by --shift. BED inputs can change order even on failure.
  Short spans can leave side files but no plot. Retry on copies and check the plot.
projects.pineapple agp, check and breakpoints run even with --help. Read the source. Never probe real directories.
  agp and check read assembly-order.txt. check and breakpoints read chimeric-scaffolds.txt. agp needs
  SCAFFOLD-SPLIT.fasta and can rebuild SCAFFOLD-SPLIT.fasta.sizes if absent, empty or older than the FASTA.
  This can truncate the file or a link target. A nonempty file as new as the FASTA or newer can give stale lengths
  at exit 0. Move old caches and links aside. Check lengths against the FASTA. Restore lost data from external backups.
apps.softlink link can unlink the second path first. Errors leave changes. Verify rows and use new paths. link and
  touch showed help. cp and size read stdin even with --help (silent exit 0 on EOF). Keep stdin closed. Source shows
  cp can link unused basenames, size uses stderr, touch relinks live stdin links and clean removes all links here, even broken ones.
Source review - isolate work. compara.ks calc may erase rst and syn_analysis here despite --workdir. variation.str
  lobstr (import failed) could delete input BAM, *.bai and *.stats. assembly.automaton allpathsX, correctX and soapX
  may erase group folders when linking. assembly.hic movie may replace STEM-movie after early reads. assembly.postprocess
  overlap and overlapbatch may erase PREFIX.closure on update and error.log later. formats.genbank tofasta and getgenes
  with IDs only can erase gb_old then rename gb. variation.delly mito can delete by two BAM prefixes even with --svonly.
  See --nocleanup. apps.phylo build may clear tree/treefix or tree/work/raxml_work. Import may rewrite ~/.jcvirc.
  annotation.train augustus can erase a writable config/species target and repeat with --autotrain.
Offline GO 2026-08-05 and SO 2026-08-07 - local go-basic.obo and so.obo override independently.
  Check logged paths if a file fails. Move it aside to reset. Save versions and SHA256. Credits via
  taf-jcvi cat /opt/jcvi/share/ontology/NOTICE.txt
  formats.gff format --verifySO=verify -o FILE kept FILE on SO decode error. Missing terms can leave partial output.
  Use new FILE and compatible SO. Check exit 0, rows and fields. Avoid --chaindup with --unique or --type and
  --copy_id_attr_to_name with --invent_name_attr. Conflicts kept FILE.
graphics.histogram multi-file plots truncate a table (basenames before first dots joined by _). No --vmax left a header
  (exit 1, no PDF). For 0 to 10 per file, --bins 4 --vmin 0 --vmax 10 plotted 10 per group or 7 with --facet (exit 0,
  R halted without --facet). Discard these plots. Check stderr, table and PDF. --bins 4 --ascii left files intact.
  Stderr counts per file were 3,2,3,3 without bounds or 3,3,3,2 with --vmin 0 --vmax 10. --format png gave INPUT.pdf
  on one linear plot. --quick --noprintstats hid stats. Protect Rplots.pdf. JCVI deleted it after R. Source shows risk
  for folders too, apps.r rdotplot, graphics.assembly A50, annotation.stats histogram and compara.ks gc3 --plot.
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
Reuse personal or site resources below. Yeast R64-1-1 GFF is separate. For sam-vit-h-4b8939 (2.6 GB) allow 8 GB free.
  export TAFFISH_JCVI_RESOURCE_ID=ensembl-r116-yeast-fasta
  taf-jcvi jcvi-resources verify /jcvi-resource
  taf-jcvi cp /jcvi-resource/resource.data reference.fa
  taf-jcvi jcvi formats.fasta summary reference.fa
  Read-only search order is personal, /usr/local/share/taffish/resources/jcvi/ID, then /opt/taffish/resources/jcvi/ID.
  Copy before indexing. Auto-mount needs host Python 3. Root links resolve physically. Bad units, member links or wrong IDs fail.
  Set TAFFISH_JCVI_RESOURCE_PATH=/safe/path/to/ID or disable via TAFFISH_JCVI_RESOURCE_AUTO_MOUNT=0. Manual binds in README.
Grabseeds image options (install sam-vit-h-4b8939 first for optional SAM segmentation)
  export TAFFISH_JCVI_RESOURCE_ID=sam-vit-h-4b8939
  Docker:    TAFFISH_CONTAINER_BACKEND=docker taf-jcvi jcvi graphics.grabseeds seeds seeds.jpg --filter=sam --sam-checkpoint=/jcvi-resource/resource.data --notex --outdir=results -o seeds.tsv
  Podman:    TAFFISH_CONTAINER_BACKEND=podman taf-jcvi jcvi graphics.grabseeds seeds seeds.jpg --filter=sam --sam-checkpoint=/jcvi-resource/resource.data --notex --outdir=results -o seeds.tsv
  Apptainer: TAFFISH_CONTAINER_BACKEND=apptainer taf-jcvi jcvi graphics.grabseeds seeds seeds.jpg --filter=sam --sam-checkpoint=/jcvi-resource/resource.data --notex --outdir=results -o seeds.tsv
  CPU only. Allow 12 GB free RAM and minutes/image. Check masks and counts. Avoid --edges and --watershed with SAM
  (missing plot data). graphics.grabseeds seeds with canny --watershed exited 1 natively and wrapped. peak_local_max
  rejects indices (scikit-image 0.26.0). Only a resized JPEG appeared. Skipping --watershed worked with or without
  --edges but changes the method. Verify exit, PDF and TSV. Source shows batchseeds and calibrate may pass --watershed.
  Avoid it. Back up <folder>-output.tsv. batchseeds may create or truncate it before the first image.
Action help - see "Action help and menus" in the 1.6.12-r1 README at https://github.com/taffish/jcvi
  taf-jcvi jcvi compara.catalog ortholog --help
  taf-jcvi jcvi-resources install --help
  Percent signs break --help for 18 actions including formats.blast summary. Its --tabular rejected two columns and
  passed with 12 valid fields. Skip six missing handlers such as apps.base mergecsv. Seven modules fail on import
  (formats.vcf needs pyliftover). apps.phylo asks for Gblocks and fails at EOF. Host PATH cannot supply dependencies.
  Eight more actions exit 1 on missing imports before handling --help. Skip them or test a separate environment.
  assembly.kmer bin, bincount and count need bitarray. compara.reconstruct adjgraph needs pygraphviz even with dot.
  formats.excel csv needs xlrd and fromcsv needs xlwt. projects.synfind venn needs matplotlib_venn.
  variation.delly mitocompile needs pyliftover via formats.vcf. utils.aws ip --help prints usage on stdout at exit 1.
  apps.biomart menu and bed --help print doctest errors (help exits 0). Verify service access. Phytozome needs a JGI token.
