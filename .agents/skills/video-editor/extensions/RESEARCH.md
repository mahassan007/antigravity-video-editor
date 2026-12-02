# Reuse decisions

Reviewed on 2026-12-02. Pinned commits are recorded in sources.json.

| Source | Decision | Reason |
| --- | --- | --- |
| browser-use/video-use | Vendor MIT helpers and tests | Existing EDL renderer, original-stream edits, fades, transcript packing and visual waveform review |
| remotion-dev/skills | Install official pinned skills locally | Reuse current official composition, Arabic text, font and rendering guidance through its own repository |
| inspiriflow/awesome-motion-graphics | Vendor MIT recipes with numbered catalog | Existing 45 detailed portrait effect specifications, examples and asset prerequisites |
| inspiriflow preview-studio | Adapt layout ideas for seven user-prop compositions | Its original previews use mascot assets and invented sample metrics. User compositions use supplied text and media instead |
| Deym0121/video-edit-studio | Research lead, not imported | Search surfaced Apple Vision person segmentation, while this workspace needs Windows support |
| pb-crackers/directors-cut | Research lead, not imported | Search surfaced macOS-specific foreground extraction |
| Ahsuu27488/edit-recreator | Research lead, not imported | Larger reference-recreation pipeline adds several models and tools beyond the current extension |
| Existing ytb-edit-kit engine | Retain | Continue the existing caption, storyboard and reusable HTML engine workflow |

References:
- https://github.com/browser-use/video-use
- https://github.com/remotion-dev/skills
- https://github.com/inspiriflow/awesome-motion-graphics
- https://github.com/Deym0121/video-edit-studio
- https://github.com/pb-crackers/directors-cut
- https://github.com/Ahsuu27488/edit-recreator

## Mapping the supplied references

For the 42-second talking-head example, relevant recipes are reel-wall, reel-orbit, glass-panels and animated keyword captions. Caption font choice is a separate approved job decision. These observations come from sampled visuals, with audio unverified.

For the effect-library example, the adopted feature is a browsable numbered catalog with names, prerequisites, recipe links and preview links where upstream supplied them. Numbered IDs refer to our catalog, not the other website's numbering.

TextBehind and person-occluding orbit effects require a quality-checked foreground matte. NestedZoom is a repeated-frame effect. Smooth cross-image infinite zoom needs nested images designed for that transition.
