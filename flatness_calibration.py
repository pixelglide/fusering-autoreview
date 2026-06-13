# Calculate flatness for all meshes in specificed folder
import trimesh
import numpy as np

# Load mesh
mesh = trimesh.load('fusering_demo.stl')

# Group coplanar triangles by surface normal vectors into facets (find each flat surface) 
facets = mesh.facets

# Calculate the area and surface normal vector (direction pointing outward) of each facet, store in arrays
facet_areas = mesh.facets_area
facet_normals = mesh.facets_normal

# Find the index of the facet with the largest surface area (likely bottom surface), isolate surface normal vector and area
largest_facet_index = np.argmax(facet_areas)
mesh_bottom_area = facet_areas[largest_facet_index]
mesh_bottom_normal = facet_normals[largest_facet_index]

# Reorient mesh so that the largest face is pointing downwards using a rotation matrix (if already pointing downwards, rotation matrix = 0, no effect)
target_surface_normal = np.array([0, 0, -1])
rotation_matrix = trimesh.geometry.align_vectors(mesh_bottom_normal, target_surface_normal)
mesh.apply_transform(rotation_matrix)

# Calculate surface area of the bottom face of the mesh bounding box
box_dimensions = mesh.extents
box_bottom_area = box_dimensions [0] * box_dimensions[1]

# Calculate surface area ratio (bottom of mesh to bottom of bounding box)
surface_area_ratio = mesh_bottom_area / box_bottom_area

# Output ratio [replace with storage to file]
print(surface_area_ratio)