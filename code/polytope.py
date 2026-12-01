"""Convex hull of EFM points (e.g. Geobacter fraction, acetate and succinate uptake).

The points can span fewer than 3 dimensions - e.g. at the max. growth rate the
fraction is fixed, so all points lie in a plane. scipy's ConvexHull fails on such
flat point sets, so the hull is then calculated in the plane (or on the line).
"""
import numpy as np
from scipy.spatial import ConvexHull


def _flatten(points, tol=1e-6):
    """Points in coordinates of the subspace they span, e.g. 2D coordinates if they lie in a plane."""
    centered = points - points.mean(axis=0)
    eigenvalues, eigenvectors = np.linalg.eigh(centered.T @ centered)  # ascending
    spread = np.sqrt(np.clip(eigenvalues, 0, None))
    directions = eigenvectors[:, spread > tol * spread.max()]
    return centered @ directions


def hull_corners(points):
    """Indices of the points that are corners of the convex hull."""
    flat = _flatten(points)
    dim = flat.shape[1]
    if dim >= 2:
        return ConvexHull(flat).vertices
    if dim == 1:
        return np.unique([flat[:, 0].argmin(), flat[:, 0].argmax()])
    return np.array([0])


def hull_triangles(points):
    """Triangles (as point indices) of the hull surface; None if the points lie on a line."""
    flat = _flatten(points)
    dim = flat.shape[1]
    if dim == 3:
        return ConvexHull(flat).simplices
    if dim == 2:
        corners = ConvexHull(flat).vertices  # polygon, in order
        return np.array([[corners[0], corners[i], corners[i + 1]] for i in range(1, len(corners) - 1)])
    return None


def hull_edges(points, triangles):
    """Edges of the hull surface, without the diagonals that split flat faces into triangles."""
    scaled = (points - points.min(axis=0)) / np.where(np.ptp(points, axis=0) > 0, np.ptp(points, axis=0), 1)
    corner_a, corner_b, corner_c = (scaled[triangles[:, i]] for i in range(3))
    normals = np.cross(corner_b - corner_a, corner_c - corner_a)
    with np.errstate(invalid="ignore", divide="ignore"):
        normals /= np.linalg.norm(normals, axis=1, keepdims=True)

    triangles_of_edge = {}
    for t, (a, b, c) in enumerate(triangles):
        for edge in ((a, b), (b, c), (c, a)):
            triangles_of_edge.setdefault(tuple(sorted(edge)), []).append(t)
    # keep outer edges (one triangle) and edges between triangles that are not in the same plane
    return [edge for edge, ts in triangles_of_edge.items()
            if len(ts) == 1 or 1 - abs(normals[ts[0]] @ normals[ts[1]]) > 1e-8]
