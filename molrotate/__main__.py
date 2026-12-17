import sys
from pathlib import Path

try:
    import molrotate as mr
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    import molrotate as mr

# ------------------------------------------------------------------------------
def main():
    mr.AppMain(sys.argv).run()


################################################################################
if __name__ == "__main__":
    main()


################################################################################
