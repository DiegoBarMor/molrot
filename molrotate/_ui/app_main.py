from pathlib import Path

import freyacli as fy
import molrotate as mr

# //////////////////////////////////////////////////////////////////////////////
class AppMain(fy.App):
    _APP_NAME = "molrotate"
    _VERSION = mr.__version__

    # --------------------------------------------------------------------------
    def __init__(self,  argv: list[str]):
        dir_ui = Path(__file__).parent
        super().__init__(
            args = argv,
            path_fyr = dir_ui / "fy_rules.fyr",
            path_fyh = dir_ui / "fy_help.fyh",
        )
        self.subcommands = self.get_path_to_root()


    # --------------------------------------------------------------------------
    def run(self):
        path_struct = self.arg_path("path_struct", assertion = fy.PathAssertion.FILE_IN)
        path_rot = self.arg_path("path_rot", assertion = fy.PathAssertion.FILE_IN)
        path_out = self.arg_path("path_out",
            default = path_struct.with_suffix(".rot.xtc"), assertion = fy.PathAssertion.FILE_OUT
        )

        rot = mr.MolRotate.read_files(path_struct, path_rot)
        rot.rotate_bonds(path_out)


# //////////////////////////////////////////////////////////////////////////////
