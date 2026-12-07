---
title: "How to Visualize 3D Graphs for Multivariable Calculus"
seoTitle: "How to Visualize 3D Graphs for Multivariable Calculus on iPad"
description: "Can't picture z = f(x, y)? Slice it. How traces, level curves and a surface you can turn by hand make partial derivatives and saddle points click."
kind: guide
app: vizmath
published: 2026-12-07T02:16:00Z
hashtags: ["#Calculus", "#MultivariableCalculus", "#Calc3", "#MathVisualization", "#3DGraphing", "#VizMath"]
hero: /assets/posts/visualize-3d-graphs-multivariable-calculus/hero.svg
heroAlt: "A 3D surface ripples like z equals sine of x times cosine of y while a cutting plane slides through it and traces a curve"
heroCaption: "A 3D surface is a stack of 2D curves. Slide a plane through it and you can see each one."
readMinutes: 7
insightRows: [88, 89, 90]
appPitch: "VizMath graphs surfaces like z = sin(x)·cos(y) on iPhone, iPad and Mac, lets you drag a peak, a valley or a saddle point in space, and slices a surface with a moving cross-section so you can watch the 2D curve it makes. Put any surface on your desk in AR. Every number comes from its own math engine. Works offline, with no account, no ads and no tracking."
---

**Short answer:** stop trying to see the whole surface at once. Cut it. Hold y fixed and you get an ordinary 2D curve in x (a trace). Hold z fixed and you get a level curve, like a contour line on a hiking map. Most of Calc 3 is about those slices: a partial derivative is the slope of one trace, a gradient points across the level curves, and a saddle point is where one trace has a minimum and the other a maximum. Once you can move the slice yourself, the surface stops being a blur.

Plenty of students who were fine in Calc 1 and 2 hit a wall here. It's rarely the algebra. It's that nobody can draw a convincing 3D surface on a whiteboard.

## Start with one surface and three views

Take z = x² − y², the classic saddle. Look at it three ways:

1. **From above (level curves).** Set z = 0, 1, −1, 2. You get pairs of hyperbolas, plus two crossing lines at z = 0. That X shape in the middle is the saddle point.
2. **From the front (traces with y fixed).** Set y = 0: z = x², a parabola opening up. Set y = 1: z = x² − 1, the same parabola shifted down.
3. **From the side (traces with x fixed).** Set x = 0: z = −y², a parabola opening down.

Up in one direction, down in the other. That is a saddle, and you didn't need to picture anything to find it.

## Partial derivatives are slopes of slices

∂z/∂x at a point is the slope of the trace you get by holding y fixed there. For z = x² − y², ∂z/∂x = 2x, which is just the derivative of that parabola. ∂z/∂y = −2y is the slope of the other slice. If a teacher says "the partial in x is 4 at (2, 1)", they mean: cut the surface at y = 1, and the curve you see has slope 4 at x = 2.

This is the moment it helps to move the slice continuously. Drag the plane from y = −2 to y = 2 and watch the parabola sink, and the abstract notation becomes something you can see.

<figure class="op-shot"><img src="/assets/images/vizmath/iphone-06-surface-intersection.jpg" alt="VizMath slicing a saddle surface with a horizontal plane and showing the intersection curve" loading="lazy" width="390" height="848"><figcaption>A plane cutting the saddle, with the intersection curve drawn where they meet.</figcaption></figure>

## Level curves are a map

If the surface were a hill, level curves would be its contour lines. Close together means steep. Far apart means flat. The gradient vector at any point is perpendicular to the level curve through it, pointing uphill. Students who have read a topographic map already know this, they just haven't been told.

## Tools that help, and what to look for

Any 3D grapher helps more than a textbook figure, because you can turn the surface. GeoGebra 3D and CalcPlot3D are free and good. When you pick a tool, look for:

- **Rotation you control directly**, not just preset views.
- **A plane you can slide** through the surface while seeing the cross-section curve.
- **Sliders for parameters**, so z = a·x² − y² can morph from bowl to saddle as you drag a.
- **AR or a physical model** if you're a hands-on learner. Seeing a saddle at real size on your desk makes the shape stick.

<figure class="op-shot"><img src="/assets/images/vizmath/iphone-03-3d-wave-surface.jpg" alt="VizMath showing the surface z = a sin(x) cos(y) in 3D with sliders for a and t" loading="lazy" width="390" height="848"><figcaption>z = a·sin(x)·cos(y), with sliders you can drag while the surface responds.</figcaption></figure>

## Where VizMath fits

I build VizMath at ORIENTPRO, and the moving cross-section is the feature I care most about. You type a surface, drag peaks and saddle points in space, and slide a plane through it to see the 2D curve it cuts. On iPhone and iPad you can put the surface on a table in AR and walk around it. It works offline without an account, and the numbers come from its own math engine rather than a guess.

<figure class="op-wide"><img src="/assets/images/vizmath/ar-saddle-cut-transparent.png" alt="A saddle surface cut by a plane, rendered in VizMath for AR view" loading="lazy" width="900" height="900" style="max-width:420px"><figcaption>The same saddle, ready to place on your desk in AR.</figcaption></figure>

Sources: [Paul's Online Math Notes: Calculus III](https://tutorial.math.lamar.edu/classes/calciii/calciii.aspx) · [CalcPlot3D](https://c3d.libretexts.org/CalcPlot3D/index.html) · [GeoGebra 3D Calculator](https://www.geogebra.org/3d)
