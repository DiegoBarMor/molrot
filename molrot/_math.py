import numpy as np

# //////////////////////////////////////////////////////////////////////////////
class Math:
    # --------------------------------------------------------------------------
    @staticmethod
    def get_angle_between_vectors(v1: np.ndarray, v2: np.ndarray) -> float:
        """
        Returns the angle in radians between two vectors v1 and v2.
        v1, v2: numpy arrays of shape (3,)
        """
        dot_product = np.dot(v1, v2)
        norm_v1 = np.linalg.norm(v1)
        norm_v2 = np.linalg.norm(v2)
        if norm_v1 == 0 or norm_v2 == 0:
            raise ValueError("One of the input vectors is zero; angle is undefined.")
        cos_angle = dot_product / (norm_v1 * norm_v2)
        return np.arccos(np.clip(cos_angle, -1.0, 1.0))  # clip to avoid numerical errors


    # --------------------------------------------------------------------------
    @staticmethod
    def get_normal_vector(v0: np.ndarray, v1: np.ndarray, v2: np.ndarray) -> np.ndarray:
        """
        Returns the unit normal vector perpendicular to the plane defined by v0, v1, v2.
        v0, v1, v2: numpy arrays of shape (3,)
        """
        a = v1 - v0
        b = v2 - v1
        normal = np.cross(a, b)
        norm = np.linalg.norm(normal)
        if norm == 0: raise ValueError("Input vectors are colinear; normal vector is undefined.")
        return normal / norm


    # --------------------------------------------------------------------------
    @staticmethod
    def rotate_vectors(points: np.ndarray, origin: np.ndarray, axis: np.ndarray, rotation: float) -> np.ndarray:
        """
        Rotate points (n,3) around and axis by a given rotation (in radians).
        """
        return Math._rodrigues_rotate(
            points = points - origin,
            axis = axis,
            theta = rotation
        ) + origin


    # --------------------------------------------------------------------------
    @staticmethod
    def _rodrigues_rotate(points, axis, theta) -> np.ndarray:
        """
        Rotate points (n,3) around and axis by a given rotation (in radians), using Rodrigues' rotation formula.
        """
        axis = axis / np.linalg.norm(axis)
        cos_theta = np.cos(theta)
        sin_theta = np.sin(theta)
        cross = np.cross(points, axis)
        dot = np.dot(points, axis)
        ### dot is (n,) shape, need to expand dims for broadcasting
        return points * cos_theta + cross * sin_theta + \
            np.expand_dims(dot, axis=1) * axis * (1 - cos_theta)


# //////////////////////////////////////////////////////////////////////////////
