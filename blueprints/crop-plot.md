# Blueprint: crop-plot

ID: crop-plot | Type: parametric | Complexity: simple (2)
Purpose: hydrated starter agricultural plot for wheat, potatoes, carrots or beetroot.

## Parameters
- W = cultivation footprint width, D = depth, including water cells but excluding outer paths/fences. Default 8×8; accept 3–16 per axis.
- Anchor = approved minimum corner of the soil layer (local 0,0,0); +x east, +z south by default, +y up. Keep soil flat and supported.
- Crop selected by human, available hoe, seeds/crops, water buckets/source, suitable dirt and lighting. No unapproved changes to existing plots.
- This is for ordinary hydrated farmland crops, not a universal design for sugar cane, melons or other special plants.

## Irrigation rule
Split each axis into consecutive segments up to 9 blocks long, beginning at 0. For each segment choose its middle integer coordinate (start + floor((length-1)/2)). Place a contained source-water cell at every intersection of these middle coordinates, at the soil level y=0. All remaining footprint cells become tilled farmland; plant at y=1.
- 8×8: water at (3,0,3), up to 63 planting cells.
- 16×16: water at (4,0,4), (12,0,4), (4,0,12), (12,0,12), up to 252 planting cells.
- A standard water source hydrates farmland within 4 horizontal blocks including diagonals. Use actual hydration checks; create safe paths or reduce planting area if access requires it.
- Water-cell cavities must be approved, contained and safe; never flood nearby property. Paths, fences and lighting beyond the footprint are separately authorized.

## Execution and verification
Survey ground and water availability. Mark plot and irrigation, place/verify water without overflow, till approved soil, plant only available authorized crop, then verify hydration, planting and safe access. Do not trample farmland or harvest unrelated crops. If this is too large for one task, build by segment and confirm each. Record actual plot bounds, nearby gate/storage and crop type if requested. Maintain via the farming procedure, not an indefinite loop.
