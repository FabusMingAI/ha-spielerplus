# Integration icon

The calendar and ball icon is original artwork for SpielerPlus Bridge, licensed
under this repository's MIT license. It is not the SpielerPlus or Home Assistant
logo. `icon.svg` is the editable source; the integration ships 256px and 512px PNG
versions in `custom_components/spielerplus/brand/`.

To regenerate from the repository root with CairoSVG installed:

```bash
cairosvg docs/brand/icon.svg -o custom_components/spielerplus/brand/icon.png -s 1
cairosvg docs/brand/icon.svg -o custom_components/spielerplus/brand/icon@2x.png -s 2
```
