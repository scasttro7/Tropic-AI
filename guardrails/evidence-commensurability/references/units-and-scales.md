# Units of Observation, Units of Analysis, and Scale

## The distinction that matters most

The single most common hidden error in multi-method research is **unit mismatch** — comparing conclusions that were drawn at different levels without explicit acknowledgment.

**Unit of observation**: what was actually measured or observed (the entity that generated the data point).
**Unit of analysis**: the entity about which conclusions are drawn.

These are often not the same thing, and the gap between them requires explicit bridging assumptions.

---

## Common unit pairs and their mismatches

| Evidence type | Typical unit of observation | Typical unit of analysis | Common mismatch |
|--------------|----------------------------|--------------------------|-----------------|
| Satellite pixel (30m) | 30×30m ground cell | Landscape / biome | Pixel results extrapolated to community experience |
| Household survey | Individual respondent | Household / community / population | Individual responses aggregated without sampling justification |
| Semi-structured interview | Individual or group session | Community / territory | N=5 interviews generalized to "the community" |
| Forest inventory plot | Individual tree | Forest stand / landscape | Plot-level mortality extrapolated to landscape |
| Administrative record | Legal/administrative entity | Actual physical or social condition | "Protected area" on paper ≠ "protected area" in practice |
| Traditional knowledge | Knowledge holder / practice site | Territory / relational system | Individual elder's knowledge treated as community consensus — or vice versa |
| Camera trap | Detection event at station | Species population | Station detections extrapolated to territory-wide abundance |

---

## The ecological fallacy and its reverse

**Ecological fallacy**: inferring individual-level relationships from aggregate data.
- Regional correlation between forest cover and well-being does not imply the same correlation at household level.

**Atomistic fallacy** (reverse): inferring aggregate-level patterns from individual-level data.
- Five community members reporting resource loss does not mean the reserve-level trend is negative.

Both errors involve treating a finding at one unit of analysis as if it applied at another. The skill must flag both.

---

## Scale: spatial and temporal

### Spatial scale dimensions

| Dimension | What to assess |
|-----------|---------------|
| **Resolution** | What is the smallest unit distinguishable? (pixel size, plot area, interview catchment) |
| **Extent** | How large is the total area covered? (site, community, municipality, biome) |
| **Aggregation logic** | How were fine-scale observations combined into coarse-scale conclusions? Is this logic explicit? |

**Key rule**: a finding at one spatial scale cannot be directly compared to a finding at a different spatial scale without explicit transformation — and that transformation changes the claim.

### Temporal scale dimensions

| Dimension | What to assess |
|-----------|---------------|
| **Collection date** | When was the data collected? |
| **Reference period** | What time window does the data describe? |
| **System dynamics** | Is the phenomenon stable or dynamic within that window? |
| **Lag effects** | Could events between collection dates explain apparent differences? |

**Key rule**: "recent" is not a temporal scale. Two sources both labeled "recent" may describe different states of a system that changed between their collection dates.

---

## Checklist for unit and scale assessment

For each evidence source, answer:

1. What was the unit of observation? (what entity generated each data point?)
2. What is the unit of analysis? (what entity does the conclusion refer to?)
3. What bridging assumption connects the two? (sampling, aggregation, modeling)
4. What is the spatial resolution and extent?
5. What is the temporal reference period and collection date?
6. Are these compatible with the other sources being compared?

If any answer is unknown → flag as `insufficient_information` and ask before proceeding.
