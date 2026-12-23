# Blueprint: fenced-enclosure

ID: fenced-enclosure | Type: parametric | Complexity: simple (2)
Purpose: livestock pen or protected outdoor region.

## Parameters
- W = outside width, D = outside depth, inclusive of fence blocks; default 8×8; accept 3–16 per axis.
- Anchor = gate block at (0,0,0) on front edge; human selects world coordinate and outward cardinal facing. Local +z is inward, +x right while looking outward, +y up. For north these equal world +z,+x,+y; rotate for other facings.
- Fence and matching gate type; flat supported terrain. No unapproved leveling, excavation, blocked route or removal of structures.

## Geometry and quantities
L = floor((W-1)/2), R = W-1-L. At y=0, place fence on perimeter x=-L..R, z=0..D-1 where x=-L or x=R or z=0 or z=D-1, counting corners once. Replace (0,0,0) with one operable gate. Fence count = 2W+2D-5; gate count = 1. 8×8 uses 27 fences plus 1 gate; 16×16 uses 59 fences plus 1 gate. Interior area (W-2)×(D-2).
- Preserve walkable entry/exit clearance and nearby access.
- Interior terrain is not part of the blueprint; retain natural ground unless changes are approved.
- Add animal shelter, lighting, feeding or storage only when requested.

## Execution and verification
Survey the perimeter, check resources and mark bounds. Place one bounded side at a time, then gate, then verify continuity, actual connections, no escape gaps or adjacent climbable terrain, and accessible gate. Do not capture/kill/breed animals unless a separate objective authorizes it. Record region bounds and gate as an interactable only if observed and requested. Report results and stop.
