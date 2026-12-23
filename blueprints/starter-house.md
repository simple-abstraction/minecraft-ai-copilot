# Blueprint: starter-house

ID: starter-house | Type: parametric | Complexity: simple (2)
Purpose: functional, expandable rectangular survival shelter.

## Parameters
- W = outside width in blocks, D = outside depth in blocks, both inclusive of walls; default 5×5 for first test. Accept 5–16 per axis (8×8 and 16×16 supported as design parameters, not tested execution).
- Wall height H = 3 blocks, flat roof; do not scale height automatically.
- Anchor = lower door block at world (X,Y,Z), facing outward in a human-approved cardinal direction. Local +z is inward, local +x is to the right while looking outward, +y is up. For north-facing door these equal world +z, +x, +y; for south/east/west rotate local x,z to (-x,-z), (-z,x), (z,-x), respectively.
- Floor = cobblestone, walls and flat roof = wooden planks, door = compatible wooden door, windows = glass blocks, lighting = torches. Substitutions require approval.
- First safe site: flat, supported, unoccupied; no unapproved excavation or damage to villagers, builds or terrain.

## Geometry
Let L = floor((W-1)/2), R = W-1-L. The footprint is x=-L..R, z=0..D-1. Local y=0 is the lower door and interior walking height; floor y=-1 is directly below it. Door at (0,0,0), upper half at (0,1,0); use a real two-block door placement. For even width, this convention places the door slightly left of center.
- Floor: rectangular W×D layer at y=-1, supported and approved.
- Walls: perimeter where x=-L or x=R or z=0 or z=D-1, for y=0..H-1; exclude the two door cells and the two window cells.
- Windows: glass at (-L,1,floor(D/2)) and (R,1,floor(D/2)).
- Roof: complete W×D layer at y=H.
- Interior: leave clear, reachable and lit. Place requested bed/storage/workstations only if supplied and explicitly authorized. Safe home anchor is (0,0,1), not the doorway itself.

## Material estimate
Floor W*D cobblestone; roof W*D planks; walls H*(2*W+2*D-4)-4 planks; 2 glass blocks, 1 door item (occupies two blocks), at least 2 torches as appropriate. Counts exclude scaffolding and optional interior fittings. Default 5×5: 25 cobblestone, 69 planks, 2 glass, 1 door, lighting. Recalculate for changed size; check actual inventory and support needs.

## Execution and verification
Follow Copilot control and building policies. Survey exact footprint/height and approve terrain changes before acting. Give Task one stage at a time: floor, walls/openings, roof, door/windows, lighting, optional furnishings. Verify placement after each stage; stop for supplies, obstacles or unsafe access. Confirm usable door, no unintended holes, safe interior and access. Ask before design changes; remember home only if human designates it. This blueprint is guidance, not a native structure command.
