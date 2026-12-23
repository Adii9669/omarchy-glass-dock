# Glass Dock for Omarchy

A frosted glass dock with rounded corners and a smooth magnification wave. Move the pointer along the dock to enlarge an icon, see its app name, and move neighboring icons aside. Running apps have indicator dots. The dock uses bundled artwork from installed apps and custom tiles for common Omarchy utilities.

## Install

Tested with Omarchy 4.6.2. Requires the Omarchy shell, Hyprland, Python 3.9 or newer, and JetBrainsMono Nerd Font for the utility glyphs.

```sh
omarchy plugin add https://github.com/Adii9669/omarchy-glass-dock.git --enable
omarchy dock background glassy
```

Glass Dock replaces the built-in dock while enabled and reads your existing pins, position, and visibility settings. If you already have the original local clone named `adii.dock`, Omarchy will report the ID as already installed.

### Enable blur through the glass

The dock tint is more transparent than Omarchy’s default blur cutoff. To blur the window behind the shelf, add this rule after the default toggle imports in `~/.config/hypr/hyprland.lua`:

```lua
if package.searchpath("dock-glassy", package.path) then
  hl.layer_rule({
    match = { namespace = "^omarchy-dock$" },
    blur = true, xray = false, ignore_alpha = 0.08,
  })
end
```

Apply with `hyprctl reload` and check `hyprctl configerrors`. The blur needs compositor blur enabled.

## Update or switch back

```sh
omarchy plugin update adii.dock
```

To switch back to the built-in dock, run `omarchy plugin disable adii.dock`.

Based on the Omarchy dock by the Omarchy project. Distributed under the [MIT license](LICENSE).
