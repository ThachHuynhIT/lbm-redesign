# LBM website redesign (design preview)

Static redesign of lbm-vn.vn, Vietnamese at the root and English in `/en`.
This is a design preview, not LBM's official website; pages carry a notice and `noindex`.

## Edit content
All text lives in `build.py`. After editing, regenerate the HTML:

```
python build.py
```

Styles: `assets/style.css`. Images are stored in `assets/img` (copied from lbm-vn.vn, resized and compressed).
