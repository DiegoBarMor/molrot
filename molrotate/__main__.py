import sys
from pathlib import Path

try:
    import molrotate as mr
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    import molrotate as mr

# ------------------------------------------------------------------------------
def main():
    path_out = PATH_PDB.with_suffix(".rot.xtc")
    rot = mr.MolRotate.read_files(PATH_PDB, PATH_ROT)
    rot.rotate_bonds(path_out)


################################################################################
if __name__ == "__main__":
    PATH_PDB = Path(sys.argv[1])
    PATH_ROT = Path(sys.argv[2])
    main()


################################################################################
