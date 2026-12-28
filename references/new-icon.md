# Add an icon

Add one entry to `I` in `scripts/icons.py`. Grid 120 x 120, four parts:

`'name': (object, details on the object, pane outline, sign on the pane)`

1. **Object:** one filled silhouette, about 70 x 90, upper right (centre near 70,46). Recognisable without the pane. No small parts.
2. **Details:** at most two white lines or dots, `line(path, 4, '#fff', .85)`.
3. **Pane:** lower left, covers about a third of the object so the blur shows. Rounded square `rr(10,46,62,60,15)` or circle `ci(40,76,28)`. Path text only, no tag.
4. **Sign:** one simple sign, line width 5 to 6, round ends, clear of the pane edge by 10 or more.

Object says **what**, sign says **what about it**: person + tick = talent, coin + down arrow = lower cost, cloud + gear = operations.

Write colours only as the emerald originals already used there (`#038e43`, `#4cc288`, `#026b32`, `#12a05a`) or `#fff`: other values do not follow the brand colour. Helpers: `rr(x,y,w,h,r)`, `ci(x,y,r)`, `line(path,width,colour,opacity)`.

Then run it with `--sheet` next to `security ai speed` and compare weight, size and pane position. View it at 48 px too.
