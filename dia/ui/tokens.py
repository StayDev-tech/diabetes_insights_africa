"""Colour tokens (docs/ux_ui_guidelines.md, 3.4 light and 3.7 dark). Code uses the role, never the hex."""

LIGHT = {
    "background": "#F4F7F5", "surface": "#FFFFFF", "border": "#E2E8F0",
    "text": "#142D3A", "text-secondary": "#54717A", "accent": "#127A72",
    "amber": "#E8B45B", "note": "#FBF3E4", "hero": "#142D3A", "focus": "#142D3A",
    "on-hero": "#F4F7F5", "on-hero-secondary": "#D5E0E2", "hero-line": "#55737E",
}
DARK = {
    "background": "#0C1C25", "surface": "#142D3A", "border": "#2C4A57",
    "text": "#F4F7F5", "text-secondary": "#A9BEC4", "accent": "#5CC7BC",
    "amber": "#E8B45B", "note": "#1D3843", "hero": "#173543", "focus": "#E8B45B",
    "on-hero": "#F4F7F5", "on-hero-secondary": "#D5E0E2", "hero-line": "#55737E",
}


def css_variables(mode):
    colours = DARK if mode == "dark" else LIGHT
    return ":root {" + "".join(f"--dia-{name}: {value};" for name, value in colours.items()) + "}"
