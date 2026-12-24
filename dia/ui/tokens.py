"""Colour tokens (docs/ux_ui_guidelines.md, 3.4 light and 3.7 dark). Code uses the role, never the hex."""

LIGHT = {
    "background": "#F4F7F5", "surface": "#FFFFFF", "border": "#E2E8F0",
    "text": "#142D3A", "text-secondary": "#54717A", "accent": "#127A72",
    "amber": "#E8B45B", "note": "#FBF3E4", "hero": "#142D3A", "focus": "#142D3A",
    "on-hero": "#F4F7F5", "on-hero-secondary": "#D5E0E2", "hero-line": "#55737E", "highlight": "#142D3A",
    "women": "#0A8F84", "men": "#B7791F", "control": "#7D919A", "grid": "#E6EBE9", "no-data": "#C9D0CD", "land": "#E9EDEB",
}
DARK = {
    "background": "#0C1C25", "surface": "#142D3A", "border": "#2C4A57",
    "text": "#F4F7F5", "text-secondary": "#A9BEC4", "accent": "#5CC7BC",
    "amber": "#E8B45B", "note": "#1D3843", "hero": "#173543", "focus": "#E8B45B",
    "on-hero": "#F4F7F5", "on-hero-secondary": "#D5E0E2", "hero-line": "#55737E", "highlight": "#E8B45B",
    "women": "#2FA79B", "men": "#C98A2B", "control": "#7F99A3", "grid": "#24424F", "no-data": "#4A5B63", "land": "#1C3643",
}

# Map classes, from the lowest to the highest estimate. Reversed on dark, so that higher always stands out more.
RAMP = {
    "light": ("#7DC3B9", "#55AEA2", "#2E9488", "#18786E", "#0F5C55", "#0A403C"),
    "dark": ("#2F6F6C", "#338A83", "#45A79D", "#6CC2B7", "#9ADBD1", "#CFF3EC"),
}
# Five countries at most in one chart, always in this order (docs/ux_ui_guidelines.md, 13.3).
COUNTRY_COLOURS = {
    "light": ("#2F6DB5", "#C2562F", "#6A4CA8", "#B07A00", "#B4467F"),
    "dark": ("#5B9BE0", "#D9693F", "#9479D6", "#B98A1E", "#D0659B"),
}


def colours_of(mode):
    return DARK if mode == "dark" else LIGHT


def css_variables(mode):
    colours = colours_of(mode)
    return ":root {" + "".join(f"--dia-{name}: {value};" for name, value in colours.items()) + "}"
