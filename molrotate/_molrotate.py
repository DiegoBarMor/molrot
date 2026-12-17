import numpy as np
from pathlib import Path

import molutils as mu
import molrotate as mr

# //////////////////////////////////////////////////////////////////////////////
class MolRotate:
    def __init__(self, universe, rot_instrs: list[mr.Instruction]):
        self.name: str = "Unnamed"
        self.universe = universe
        self.rot_instrs = rot_instrs


    # ------------------------------------------------------------------------------
    @classmethod
    def read_files(cls, path_pdb: Path, path_rot: Path):
        u = mu.MDAUtils.create_universe_quiet(path_pdb)
        rot_instrs = mr.Instruction.load_rot(path_rot)
        obj = cls(u, rot_instrs)
        obj.name = Path(path_pdb).name
        return obj


    # ------------------------------------------------------------------------------
    def rotate_bonds(self, path_out: Path):
        import MDAnalysis as mda
        natoms = len(self.universe.atoms)
        with mda.Writer(str(path_out), natoms) as writer:
            for instr in self.rot_instrs:
                print(f">>> Generating {instr.nrots} rotational configurations for {self.name}...")
                angles = np.deg2rad(np.linspace(
                    instr.rot_start, instr.rot_end, instr.nrots, endpoint = False
                ))
                for angle in angles:
                    rotated_u = self.calc_bond_torsion(angle, instr)
                    writer.write(rotated_u.atoms)


    # ------------------------------------------------------------------------------
    def calc_bond_torsion(self, angle_rotation: float, instruction: mr.Instruction) -> mda.Universe:
        """
        Perform rotation of atoms in a universe based on the torsion index and the desired angle (in radians).
        Returns the rotated atoms.
        """
        u = self.universe.copy()
        atoms_rotate = u.select_atoms(instruction.query_torsion) # (n,)
        atoms_pivot0 = u.select_atoms(instruction.query_pivot0)  # (1,)
        atoms_pivot1 = u.select_atoms(instruction.query_pivot1)  # (1,)
        assert len(atoms_pivot0) == 1
        assert len(atoms_pivot1) == 1

        pos_rotate = atoms_rotate.positions    # (n,3)
        pos_pivot0 = atoms_pivot0.positions[0] # (3,)
        pos_pivot1 = atoms_pivot1.positions[0] # (3,)

        atoms_rotate.positions = mr.Math.rotate_vectors(
            points = pos_rotate,
            origin = pos_pivot1,
            axis = pos_pivot1 - pos_pivot0,
            rotation = angle_rotation
        )
        return u


# //////////////////////////////////////////////////////////////////////////////
