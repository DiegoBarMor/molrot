import re
from pathlib import Path

import molrotate as mr

# //////////////////////////////////////////////////////////////////////////////
class Instruction:
    def __init__(self,
        query_torsion: str, query_pivot0: str, query_pivot1: str,
        rot_start: float, rot_end: float, nrots: int,
    ):
        self.query_torsion = query_torsion
        self.query_pivot0 = query_pivot0
        self.query_pivot1 = query_pivot1
        self.rot_start = rot_start
        self.rot_end = rot_end
        self.nrots = nrots

    # --------------------------------------------------------------------------
    @classmethod
    def load_rot(self, path_rot: Path, char_comment = "#") -> "list[mr.Instruction]":
        def remove_comments(line: str) -> str:
            idx = line.find(char_comment)
            return (line if idx == -1 else line[:idx]).strip()

        path_rot = Path(path_rot)
        if not path_rot.is_file():
            raise FileNotFoundError(f"The specified ROT file '{path_rot}' does not exist or is not a file.")
        data = '\n'.join(map(remove_comments, path_rot.read_text().splitlines()))

        re_float = r"\d+(?:\.\d*)?|\.\d+"
        pattern = ''.join((
            r"TORSION\s+(.+?)\s+",
            r"PIVOT_TAIL\s+(.+?)\s+",
            r"PIVOT_HEAD\s+(.+)\s+",
            r"ROTATE\s+("+re_float+r")\s+("+re_float+r")\s+(\d+)\s*",
        ))
        return [
            mr.Instruction(
                query_torsion = m.group(1),
                query_pivot0 = m.group(2),
                query_pivot1 = m.group(3),
                rot_start = float(m.group(4)),
                rot_end = float(m.group(5)),
                nrots = int(m.group(6)),
            ) for m in re.finditer(pattern, data, re.MULTILINE)
        ]


# //////////////////////////////////////////////////////////////////////////////
