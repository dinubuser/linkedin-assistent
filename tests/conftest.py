import pathlib
import sys

sys.dont_write_bytecode = True

REPO = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "werkzeuge"))
sys.path.insert(0, str(REPO / "kern" / "slop-check"))
sys.path.insert(0, str(REPO / "claude-code" / "skills" / "linkedin-recherche"))
