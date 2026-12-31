"""Select fixed offline ontologies without changing the upstream parser."""
from pathlib import Path
import sysconfig

path = Path(sysconfig.get_paths()["purelib"]) / "jcvi/formats/obo.py"
source = path.read_text()
old = '''    from jcvi.apps.base import download

    so_file = download(obo_url, debug=False)

    return GODag(so_file, prt=prt), so_file'''
new = '''    # TAFFISH selects the input to the upstream GODag parser.
    from pathlib import Path
    from urllib.parse import urlsplit

    name = Path(urlsplit(obo_url).path).name
    packaged = {
        GO_URL: ("GO:", "GO 2026-08-05, DOI 10.5281/zenodo.21844811"),
        SO_URL: ("SO:", "SO 2026-08-07"),
    }
    selected = Path(name)
    origin = "work directory"
    try:
        selected.lstat()  # A dangling link also counts as an explicit override.
    except FileNotFoundError:
        if obo_url not in packaged:
            raise FileNotFoundError(
                f"JCVI ontology missing: prepare a local {name}. "
                "Implicit ontology downloading is disabled."
            ) from None
        selected = Path("/opt/jcvi/share/ontology") / name
        origin = packaged[obo_url][1]
    if not name or not selected.is_file() or not selected.stat().st_size:
        raise ValueError(f"Missing, empty or invalid JCVI ontology: {selected}")
    so_file = str(selected)
    logger.info("JCVI ontology: %s (%s)", so_file, origin)
    dag = GODag(so_file, prt=prt)
    if obo_url in packaged:
        prefix = packaged[obo_url][0]
        if not dag or any(not term.id.startswith(prefix) or not term.name
                          for term in dag.values()):
            raise ValueError(f"Invalid {prefix} ontology terms in {so_file}")
    return dag, so_file'''
assert source.count(old) == 1, "unexpected upstream ontology source"
patched = source.replace(old, new)
compile(patched, str(path), "exec")
path.write_text(patched)
print("JCVI offline ontology selection installed")
