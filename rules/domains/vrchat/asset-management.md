# VRChat asset management

- Preserve original imported VRChat assets.
  Use prefab variants, overrides, or derived assets for customizations
  unless direct modification is explicitly authorized.

- For personal avatar projects, keep authored assets under `Assets/Custom/`
  in needed type folders (`Prefabs`, `Materials`, `Textures`, `Animations`,
  `Meshes`, `Gimmicks`). Keep vendor asset paths intact.
- Use `Assets/Custom/Prefabs/<Avatar> Master.prefab` for shared avatar
  customization; use variants under `Prefabs/Outfits/` for outfit differences.
  Preserve existing prefab identities and upload IDs when migrating.
  Keep research scenes separate; do not require upload scenes.
- Share reusable gimmicks through VPM; keep avatar-specific placement and
  settings as prefab overrides. Apply this layout to new avatar templates.
