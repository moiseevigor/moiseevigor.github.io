---
layout: distill
title: "The Same Line, a Different Cut Locus"
subtitle: >
  If either arrival direction is allowed, which paths are still shortest? From one path in the plane to a theory of motion with line targets.
date: 2026-12-05 19:00:00 +0100
categories: [mathematics]
tags: [SE2, sub-riemannian, geodesics, cut-locus, Maxwell-strata]
series: se2-geodesics
series_title: "Geodesics on SE(2)"
series_part: 2
permalink: /mathematics/2026/12/05/se2-projective-cut-locus/
image: /public/img/posts/one-shot-three-events.svg
math: true
published: true
comments: false
description: >
  A research program for the geometry of unoriented lines and its relation to oriented motion: distances, shortest paths, cut loci, Maxwell strata, and conjugate points.
---

<div class="l-body" markdown="1">

A car pulls into a parking space. There are two ways to specify where it should finish. You can give it a position and an arrow: face this way. Or you can give it a position and a painted line: face along this line, either way. The car, its steering law, and the cost of driving have not changed. But a route that is shortest when the arrival arrow is fixed can lose as soon as the opposite arrow is allowed.

**The goal is to establish a full theory of motion with line targets and relate it to motion with arrow targets.** Given a start and a target position and line, I want to be able to give the shortest cost, list all minimizing routes (or describe a continuous family), and say how that answer changes as the target moves. Follow any one path governed by the same steering equations and the same theory should tell us when it stops being shortest with the arrow fixed, and whether allowing either arrow makes that happen earlier. I want to do this first in the plane, then in space with position and heading but without tracking rotation around the heading axis.

**Why compare the two?** Forgetting the arrow changes only what counts as an arrival. The steering law, the cost along each path, and the way nearby paths draw together all stay the same. If a route stops winning sooner, the cause is not a new force or a new singularity along that route. It is an extra competitor. That makes this a clean way to study how a small change in what we ask for can change the global answer. [What a complete theory must explain](#projected-motion-program).

The **oriented** problem requires a particular arrival arrow. The **projective** problem accepts either arrow along the same line. Here “shortest” means least total cost for driving and turning, even when the route has a longer trace on the ground.

A path’s **cut time** is the last time it is still shortest from its start. It may tie another route at that time. Continue along the path and a cheaper route takes over. The **cut locus** is the set of endpoints where shortest paths from the same start reach their cut times. We will compare two cut times for one path: one with its arrival arrow fixed, and one with either arrow allowed. **Forgetting the arrow can only bring the cut forward.** It also rearranges the ties: some old ties survive, some are hidden by a cheaper route, and new ties appear where the two arrival arrows cost the same. [The geometry behind the rule](#antipodal-bisector).

### Three paths, two different targets

- **Blue: the original path.** This is the one trip we follow as the time slider moves. At every instant, its current position and heading tell us what target to compare against. We keep tracing that same trip after it stops being shortest.
- **Purple: the same-arrow rival.** At the oriented cut, a second route arrives at the very same position and arrow as blue, for the same cost. Before that cut there is no separate purple minimizer in this example. After it, purple shows a shortest replacement to the same arrow, not necessarily the same purple route shown at the cut.
- **Orange: the opposite-arrow rival.** It starts at the same oriented state and reaches the same position, but faces the other way. It is not a rival for the oriented target. It becomes a rival in the projective space, where the two arrival arrows represent the same line. Orange is a different trip, not blue with its arrow flipped.

The **path map** shows where each route goes. The **cost plot** measures driving and turning together. The slider follows blue: its time $t$ is also the cost already traveled, because blue spends one unit of cost per unit of time.

1. Choose **1 · Projective cut** in the **Projective** view. The target is a bar without arrowheads: either arrival arrow counts. Blue and orange reach that same line for the same cost.
2. Switch to **Oriented** without moving the slider. Now you can see both arrival arrows. Blue’s arrow is required, so orange is visible for comparison but cannot win. The paths, time and costs stay put.
3. Jump to **2 · Oriented cut** without hiding orange. Blue and purple tie for the **same** arrow, but orange still wins for the line. Switch target modes at this fixed time to see why. The checkboxes only change what is drawn.

</div>

<figure class="l-middle" id="projective-cut-figure" style="margin-top:1.75rem;margin-bottom:1.75rem;scroll-margin-top:65px">
  <iframe id="projective-cut-interactive" title="Interactive Figure 1: three path layers with oriented and projective views" src="/public/research/se2-projective-cut/one-shot-three-events.html?v=interactive-theme#embed" loading="lazy" style="display:block;width:100%;height:590px;border:0;border-radius:12px"></iframe>
  <figcaption style="margin-top:.65rem"><strong>Figure 1.</strong> Move the slider to update the target, paths, and vertical line in the cost plot together. On the path map, the arrows show which way the car faces, even when it backs up. A dashed blue path has passed the cut for the selected target type. A dashed orange path is there for comparison: it cannot reach the required arrow. The cost plot keeps both arrow costs and the original path’s cost visible even when a route is hidden. The green marks in the projective view trace the lower of the two arrow costs. A crossing of routes on the path map is a shared ground position. A crossing of cost curves is an equality of costs. <a href="#how-to-read-figure-1">What the endpoints, tangents and crossings mean</a>.
  <a href="/public/research/se2-projective-cut/one-shot-three-events.html">Open the interactive figure in its own tab</a> · <a href="/public/img/posts/one-shot-three-events.svg">Timeline (SVG)</a> · <a href="/public/research/se2-projective-cut/first-tie-two-paths.svg">See both arrival arrows at the first tie (SVG)</a>.</figcaption>
</figure>
<script>
(function () {
  var frame = document.getElementById('projective-cut-interactive');
  function fit() {
    var content = frame.contentDocument && frame.contentDocument.querySelector('main');
    if (!content) return;
    function resize() {
      frame.style.height = Math.ceil(content.getBoundingClientRect().height + 4) + 'px';
    }
    resize();
    if (window.ResizeObserver) new ResizeObserver(resize).observe(content);
  }
  frame.addEventListener('load', fit);
  fit();
}());
</script>

<div class="l-body" markdown="1">

## What Figure 1 draws
{: #how-to-read-figure-1}

**Where the curves come from.** I choose one blue geodesic, a path given by the equations for candidate shortest routes, by fixing its initial parameters. I then follow that *same* solution for the whole slider, even past its cuts. At each slider time I use its position and arrow as the target and compute shortest arrivals to that arrow and to its opposite. Orange and, when needed, purple draw representatives of those minimizing routes. They are solutions of those endpoint problems, not sketches or three arbitrary geodesics. They can change as the target moves. In particular, purple at the oriented cut is blue's distinct equal-cost rival; after the cut it represents a shortest replacement at each new target. The choices specify this example, not a unique path that every initial condition would produce. The [computed event data](/public/research/se2-projective-cut/event-witnesses.txt) record the chosen endpoints and the costs of arrivals at the marks.

**Why the ends are tangent.** The map on the left shows only ground position. The car cannot slide sideways, so whenever it is moving, its velocity is its heading vector multiplied by its signed drive speed. It can face east and move west. All routes start at the origin facing east, which fixes a horizontal **tangent line**, in either direction. At the target they share one heading axis, even if orange faces the opposite way. That fixes their common tangent line at arrival as well, whenever their speeds are nonzero. The arrow shows heading, not velocity. If speed vanishes, the heading still exists but the velocity alone gives no tangent direction there. Matching tangent lines at the two ends does not force the interiors to coincide.

**Why a crossing on the left is different from a crossing on the right.** At marker 2, the blue and orange ground traces cross near $(-0.40,0.17)$. Their tangents there point along different lines, so that crossing does not even give the same projective state: position agrees, heading line does not. On the right, two curves cross when the costs they measure agree at the *same slider setting*. The two arrow-distance curves meeting means their cheapest arrivals tie for the line. The original-cost curve meeting an arrow-distance curve asks a different question: does following blue actually attain that cost? Focusing uses neither kind of crossing. It tests how sensitive blue's endpoint is to a small change in its initial parameters.

## What the two geometries ask for

The car can move forward or backward and turn in place, but it cannot slide sideways. Write its state as $q=(x,y,\theta)$: $(x,y)$ is its position on the ground and $\theta$ is the angle of its heading arrow, measured from the positive $x$-axis. This space of positions and heading arrows is called $SE(2)$, the group of planar translations and rotations.

Let $u$ be the signed driving speed (negative when backing up) and $\omega$ the turning rate. A dot means a rate of change with respect to time. With equal weights for driving and turning, the motion and the total cost $L$ of a trip from time $0$ to time $T$ are

$$
 \dot x=u\cos\theta,\qquad \dot y=u\sin\theta,\qquad \dot\theta=\omega,\qquad
 L=\int_0^T \sqrt{u^2+\omega^2}\,dt.
$$

The blue path starts at $q_0=(0,0,0)$: the origin, facing along the positive $x$-axis. At slider time $t$ its state is $q(t)=(x(t),y(t),\theta(t))$. Blue runs at **unit cost speed**: $\sqrt{u^2+\omega^2}=1$, so following it for time $t$ costs $t$.

**What does $Aq(t)$ mean?** $A$ is the operation that flips a heading arrow by a half-turn without moving the car:
 
$$
A(x,y,\theta)=(x,y,\theta+\pi)\qquad\text{(angles taken modulo }2\pi\text{)}.
$$

For instance, if $q(t)$ is at $(2,1)$ facing east, $Aq(t)$ is at $(2,1)$ facing west. This specifies a **different target**, not a turn added to the blue trip. The orange route starts at the same $q_0$ and finds its own way to the flipped target.

Write $d(p,q)$ for the least cost of any allowed route from state $p$ to state $q$ with **both arrows fixed**. The cost plot shows two such distances to the moving target:

$$
 F(t)=d(q_0,q(t)),\qquad G(t)=d(q_0,Aq(t)).
$$

Here is what the four readouts above the plots measure. Each number is a cost for driving **and turning** in the metric above, not the length of the trace you see in the plane.

- **Same arrow (purple), $F(t)$.** The cheapest cost to the original path’s current position and heading. Blue itself attains it before the oriented cut, blue and purple both attain it at the cut, and a shorter route (purple) attains it afterward.
- **Opposite arrow (orange), $G(t)$.** The shortest cost to the same position, facing the other way. It is the cost of the orange route, which is admissible for the line, not for the blue arrow.
- **Line cost (green), $\min(F(t),G(t))$.** Either heading is acceptable. Green must always equal at least one of the other two distances: restoring the heading arrow along a path to the line gives one of the two arrow arrivals with no change in cost.
- **Original cost (blue), $t$.** The cost already traveled along the original path. We run it at unit speed, so its cost equals the slider time. The purple cost equals $t$ through the oriented cut; the green cost equals $t$ only through the earlier projective cut.

## Read the numbers at the marked events
{: #read-the-figure-from-left-to-right}

<style>
#four-cost-table table { font-variant-numeric: tabular-nums; }
@media (max-width: 600px) {
  #four-cost-table table { font-size: .79rem; }
  #four-cost-table td, #four-cost-table th { padding: .38rem .34rem; }
}
</style>

<div id="four-cost-table" role="region" aria-label="Four costs at the marked events" markdown="1">

| Event | Arrow | Opposite | Line | Original |
| :--- | ---: | ---: | ---: | ---: |
| 1 · Projective cut | 1.75532 | 1.75532 | 1.75532 | 1.75532 |
| 2 · Oriented cut | 4.94677 | 4.00026 | 4.00026 | 4.94677 |
| Later arrow switch | 4.44871 | 4.44871 | 4.44871 | 5.47769 |
| 3 · First conjugate time | 4.10606 | 5.02009 | 4.10606 | 6.59773 |

</div>

**At the projective cut**, blue takes the lower route on the path map and orange the upper one. Both start with the same heading and finish at the same position with opposite headings. Both minimize to the line and cost $1.75532$, so all four numbers agree. This is the first encounter with the **antipodal bisector**, the equal-cost set for the two target arrows. There is no separate purple minimizer here. Just after the tie, orange is cheaper to the line; blue remains shortest to its own arrow.

**At the oriented cut**, blue and purple start and finish with the same respective positions and arrows. Both cost $4.94677$, so the purple distance and the blue original-cost curve agree. Orange costs only $4.00026$ and is the shortest route to the line, but it does not reach the prescribed arrow. Just past this marker, the purple cost falls below the original cost. Blue and purple exhibit an **oriented Maxwell tie**: two different shortest routes reach the same oriented state. Their tie is hidden in the line problem, since orange is still cheaper. It is not a second encounter with the antipodal bisector. A cut can also happen without a second shortest route, when paths starting with slightly different parameters begin to focus. The next marker illustrates focusing separately from either cut.

**At the later arrow switch**, purple and orange tie to the line at $4.44871$. Blue has already traveled $5.47769$, so neither of the minimizing routes is blue. This is another encounter with the antipodal bisector. The cheapest arrival heading switches back to the original path’s heading, via purple. Blue itself does not become shortest again: its earlier cheaper replacement can always be extended along the rest of the trip.

**At the conjugate time**, the original path is already past both cuts. Now compare paths generated by slightly different starting parameters. The **endpoint map** (also called the exponential map here) takes those parameters and the travel time and returns the final position and heading. A **conjugate time** is a time when this map loses rank: there is a nonzero change in the input that produces no linear change in the output. The endpoints can still differ by smaller, higher-order amounts. This test is performed on the original blue path. It does not compare the costs of two routes, and it gives the same answer whether the arrival is recorded as an arrow or a line.

## Why the first crossing counts

The part of the trip between times $s$ and $t$ costs $t-s$. The same is true after reversing every heading: reverse the sign of the driving control, leave the angular control alone, and the cost is unchanged. One way to reach $Aq(t)$ is to take a shortest route to $Aq(s)$, then follow that flipped segment. This costs $G(s)+(t-s)$, so the cheapest cost $G(t)$ cannot be greater. Subtracting $t$ gives

$$
 G(t)-t\ \le\ G(s)-s \qquad (s\le t).
$$

Before the oriented cut, $F(t)=t$, so $G(t)-t$ is also the difference between the two shortest costs. Once orange catches blue, it cannot become more expensive than blue again. In Figure 1 this difference crosses zero with slope about $-1.822$: it is positive just before the tie and negative just after. At the later crossing, orange ties the purple replacement, whose cost is already below the original blue cost $t$.

**A sharp test for an earlier cut.** If the oriented cut time is finite, check the opposite-arrow cost at the oriented cut endpoint. The projective cut is strictly earlier **if and only if** that cost is strictly less than the cost of following blue there. The forward implication follows from the inequality above: once the cost gap turns negative, it stays negative. The reverse implication follows from continuity: a strictly negative gap at the oriented cut was already negative just before it. Figure 1 passes this test because $4.00026<4.94677$.

The inequality between cut times need not be strict. Straight driving along the initial arrow stays shortest in both models, because it already attains the lower bound given by ground displacement. Also, before time $\pi/2$ no opposite-arrow tie is possible at unit weights: the two starting arrows are distance $\pi$ apart, so $G(t)\ge\pi-t>t$. Any oriented cut earlier than that is unchanged.

## What a complete theory of projected motion must explain
{: #projected-motion-program}

In spatial dimension $d$, write an oriented state as $q=(x,n)$: $x\in\mathbb R^d$ is position and $n$ is a unit vector pointing along the heading. The set of unit vectors is the sphere $S^{d-1}$, so the arrow-preserving state space is $M_d=\mathbb R^d\times S^{d-1}$. The same flip is $A(x,n)=(x,-n)$ in this notation.

Write $[q]=(x,[n])$ for the state after forgetting the arrow: $[n]$ is the line represented by either $n$ or $-n$. The space of these lines is $\mathbb{RP}^{d-1}$, called real projective space, so the position-and-line model is $P_d=\mathbb R^d\times\mathbb{RP}^{d-1}$. “Projected” here means forgetting the arrow’s sign. It still keeps the heading line as well as position.

Fix the starting arrow $q_0$. Along any path of lines there is exactly one way to restore a continuous arrow with that start. This is called a **lift**. It ends at either $q$ or $Aq$. The line model uses the same local cost as its arrow lift. That cost is well defined whichever arrow we choose: flipping every arrow and reversing the sign of driving leaves $\sqrt{u^2+\omega^2}$ unchanged. With $d_{M_d}$ and $d_{P_d}$ denoting the least costs in the arrow and line models, respectively, we get

$$
\begin{gathered}
D_+=d_{M_d}(q_0,q),\qquad D_-=d_{M_d}(q_0,Aq),\\
d_{P_d}([q_0],[q])=\min(D_+,D_-).
\end{gathered}
$$

### The antipodal bisector and the projective Maxwell set
{: #antipodal-bisector}

The arrow flip preserves costs. Therefore the cost from $q_0$ to $Aq$ equals the cost from $Aq_0$ to $q$. The condition $D_+=D_-$ says that the oriented target $q$ is equally far from **two starting states at the same position, with opposite arrows**. I call that equal-distance set in the oriented space the **antipodal bisector**. Its two sides are the regions where one starting state is strictly closer than the other. We can read the same comparison from a single starting arrow and two arrival arrows, as in Figure 1.

I use **Maxwell set** here for targets with at least two distinct globally shortest routes from the fixed start. Every shortest route to a line lifts uniquely from the fixed starting arrow, so the two-lift comparison tells us exactly which minimizers to count.

- **Inherited same-arrow Maxwell set.** Away from the bisector, keep only the routes to the cheaper arrow. A tie within that winning lift survives as an inherited tie. A tie on the more expensive lift disappears from the projective Maxwell set unless the cheaper lift independently has a tie of its own.
- **Opposite-arrow Maxwell set.** Take the image of the antipodal bisector under the map that forgets the arrow. There is at least one shortest route to each arrow. Their projections remain distinct as paths of positions **and lines**, because restoring their arrows from the same start would otherwise give the same arrival arrow.
- **Mixed ties.** On the bisector, one or both arrows may already have several shortest routes. Keep all of them. Two distinct minimizers to each arrow give four line-valued minimizers, and the same rule applies if there are more.

In short: **the projective Maxwell set is the opposite-arrow Maxwell set plus the visible part of the oriented Maxwell set.** A Maxwell point is a state reached by competing shortest routes. It is neither a crossing of ground traces nor a test of focusing. The names above describe how a tie arises; they do not imply that these sets are smooth surfaces everywhere.

For a path run at unit speed, define $\tau_{\rm opp}$ as the infimum of times with $G(t)<t$, or infinity if there are none. Then the projected cut time is the smaller of the oriented cut time and $\tau_{\rm opp}$. Using **strictly cheaper** in the definition matters: equality establishes coexistence while the original path is shortest to its arrow; strict inequality establishes loss of minimality. Figure 1 has a crossing at its first equality. The map $q\mapsto[q]$ is called the **quotient map** because it identifies $q$ and $Aq$. Near either arrow separately you can undo it by choosing the arrow close to that one. So recording lines rather than arrows leaves the rank of the endpoint map unchanged. It can still merge two different focusing endpoints into one line-valued endpoint, or leave a focusing path off the shortest-path map when the other lift is cheaper.

The planar projective Maxwell strata are not new: [Bekkers, Duits, Mashtakov and Sachkov](https://arxiv.org/abs/1704.04192) describe the competing kinds of ties, called Maxwell strata, and plot their slices at a fixed distance. Figure 1 looks at that geometry from a different angle: instead of holding the distance fixed and drawing a section, it follows a single path and lets the distance vary.

### Why the distance formula is only a start

The minimum of two numbers gives the right cost, but it does not tell us where the numbers become equal, how many routes attain either one, or what happens when an opposite-arrow tie meets a cut that was already present with the arrow fixed. Figure 1 gives a concrete test: the first tie cuts the original path; the later tie does not. At the later tie there are again two cheapest arrivals, but neither is the original path. A theory should predict that difference, not just draw the two crossings.

There is also a practical reason to distinguish a **line** from an **arrow**. In image analysis, a local fiber direction can tell you which way a strand lies without telling you which way to follow it. Choosing a sign anyway can hide a competing route. At a tie, one returned shortest path is not a unique answer; where the same lift remains strictly cheaper, small changes of the target cannot flip the winning arrow. For a related use of these motion models in fiber tracking, see [Duits and colleagues](https://arxiv.org/abs/1612.06137). The point here is to explain ambiguity in the model, not to claim that the model identifies the true fiber.

### What would count as success?

1. **In the plane, predict the first event for each path.** Starting from the known shortest-path classification for arrow targets and the known sets of projective ties, determine whether the cut stays put or moves earlier, and locate where the two mechanisms meet. Include flat crossings like C1: a vanishing slope does not tell us whether the winner changes.
2. **In space, build a map of minimizing arrivals.** For $\mathbb R^3\times S^2$ and $\mathbb R^3\times\mathbb {RP}^2$, give the shortest cost and the full set of minimizing routes. Describe the regions where one lift wins and the boundaries where routes tie. A concrete first target is a junction with exactly four shortest routes, two to each arrow: prove that these are all the minimizers, then determine which pairs tie and which remain shortest when the target moves. Count isolated minimizers and describe continuous families where they occur.
3. **Explain what projection preserves and what higher dimensions add.** Keep the **caustic**, the set of endpoints at which paths focus (the endpoint map loses rank), separate from the shortest-path map. Determine which of its branches are still minimizing and which are hidden by a cheaper lift. Then ask which parts of the classification persist beyond 3D. [The Shape of Focusing](/mathematics/2026/12/06/se2-se3-singularity-program/#axial-meridian-lab) shows why the spatial step is not just a redraw of the planar one: two same-arrow minimizing routes in a fixed plane can become an entire circle in space.

The two-lift identity is the exact starting point. The planar classification and the spatial map of minimizing arrivals are the deliverables, not results claimed here. The conjectures below test particular places where those maps are still incomplete.

## Conjectures and computed tests
{: #conjectures-to-test}

The plots below use the unit-weight reversible models, with no roll in three dimensions. The [SE(2) program timeline](/mathematics/2026/10/07/se2-geodesics-research-program/#research-timeline) traces the papers behind these questions. You can also [open the interactive companion](/public/research/se2-projective-cut/experiments/four-cut-locus-experiments.html) or [download the numerical samples](/public/research/se2-projective-cut/experiments/conjecture-samples.txt).

### C1. A smooth first planar tie can be cubic

**The original conjecture is false.** I conjectured that every smooth first tie strictly before the oriented cut was a sharp crossing. The two planar arcs below start from opposite arrows at the same position, arrive at the very same lifted state, and have identical terminal driving and turning controls. The signed distance gap still changes sign, but it does so cubically. Figure 1 remains an example of a sharp crossing.

<figure id="conjecture-figure-1" style="margin:1rem 0 1.65rem">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr));gap:.6rem">
    <img src="/public/research/se2-projective-cut/experiments/c1-a.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Mirror-image minimizing paths from opposite initial arrows to the same target">
    <img src="/public/research/se2-projective-cut/experiments/c1-b.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Computed distance gap and its cubic approximation cross with zero slope">
  </div>
  <figcaption style="margin-top:.55rem"><strong>Figure 2.</strong> The blue and orange arcs are the two minimizing arrivals. In the gap plot, solid blue is the computed distance difference and dashed orange is the cubic prediction.</figcaption>
</figure>

**How to read Figure 2.** On the left I draw the two paths starting at opposite arrows and ending at one common lifted state. Flipping every heading on the orange path gives the equivalent experiment with one starting arrow and two target arrows, without changing its spatial trace. On the right, zero on the horizontal axis is the tie at $T\approx2.35823$. The vertical value is the orange cost **minus** the blue cost. It is positive just before zero and negative just after; the winner switches even though the slope at zero is flat. The dashed curve is the cubic prediction, not a second distance.

Here is how to obtain the flat crossing without fitting a curve to the plot. In the equations generating the routes, **spatial momentum** is a constant vector $p$ whose dot product with the heading gives the signed drive speed. Run the paths backwards from an upward arrow with $p=(b,1)$, where $b$ is a number between $0$ and $1$. Let $\beta$ be the angle turned left from the upward heading. In the resulting heading $(-\sin\beta,\cos\beta)$ the drive speed is $u(\beta)=\cos\beta-b\sin\beta$. The horizontal displacement, called $X(b)$, is

$$
 X(b)=-\int_0^{\pi/2}
 \frac{u(\beta)\sin\beta}{\sqrt{1-u(\beta)^2}}\,d\beta .
$$

This is strictly increasing in $b$, with $X(0)=-1$ and $X(1)>0$ (pair $\beta$ with $\pi/2-\beta$). At the unique zero $b\approx0.6776722$, reflection gives the second arc. Reversing the paths gives the two arrivals in the figure. Their duration $T$ is less than $2kK(k)$ in the [elliptic parametrization](https://arxiv.org/abs/0807.4731), where $k=(1+b^2)^{-1/2}$ is the elliptic modulus and $K(k)=\int_0^{\pi/2}(1-k^2\sin^2\phi)^{-1/2}\,d\phi$ is the complete elliptic integral of the first kind. The duration bound puts both routes strictly before their [oriented cut](https://www.numdam.org/item/COCV_2010__16_4_1018_0/) and their distances are smooth at the tie.

In a common oriented lift, the rate of change of the gap is minus half the squared difference between the two control vectors $(u,\omega)$. Each has length one. Here those vectors agree at $T$ but their first derivatives differ by $2b$ in the angular component. Thus the leading term of the gap is $-(2b^2/3)(t-T)^3$. Since the gap is positive just before $T$ and is nonincreasing while the original path minimizes, this is its first tie. **The next question is which starting parameters give a cubic tie.**

### C2. The first planar collision with the old cut locus has a unique analytic threshold

**Still open as stated.** Among projected endpoints with equal shortest costs to both arrows, look for the smallest common cost at which at least one of the lifted endpoints also belongs to the oriented cut locus. The conjecture is that, up to planar symmetries, the first collision is isolated and is characterized by a unique admissible elliptic root on the rotating family (the pendulum in the path equations spins all the way around) where the oriented cut and first conjugate time coincide.

<figure id="conjecture-figure-2" style="margin:1rem 0 1.65rem">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr));gap:.6rem">
    <img src="/public/research/se2-projective-cut/experiments/c2-a.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Spatial endpoints of the rotating cut–conjugate branch">
    <img src="/public/research/se2-projective-cut/experiments/c2-b.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Opposite-arrow distance minus oriented cut radius crosses zero at about 2.96044">
  </div>
  <figcaption style="margin-top:.55rem"><strong>Figure 3.</strong> The purple marker identifies the computed contact on the rotating branch.</figcaption>
</figure>

**How to read Figure 3.** Each point on the left comes from a *different* original path, stopped at its own oriented cut–conjugate endpoint. On the right, the horizontal coordinate is that path’s cut radius $R$, not elapsed time along one trajectory. The vertical value is the cost to the opposite arrow minus $R$. At the purple zero, both arrows cost $R$; to its right on this branch the opposite arrow is cheaper.

The scan finds a root at $k\approx0.5011754$, radius $R\approx2.96044$, on that branch. The other arrow is reached strictly before its own oriented cut. [Bekkers et al., Proposition 3](https://arxiv.org/abs/1704.04192) report four symmetry-related conjugate contacts near $17\pi/18$. The scan checks one branch; it does not exclude an earlier collision elsewhere.

### C3. The first spatial opposite-arrow section is a sphere

**Conjecture for this restricted section.** In $\mathbb R^3\times\mathbb{RP}^2$, fix the initial arrow and restrict the final line to a chosen turning plane through it, near the perpendicular line. The displacement can still point anywhere in three dimensions. For each common distance $R$ just above $\pi/2$, the conjecture is that the equal-cost targets in this restricted section form a copy of the ordinary sphere $S^2$, with one target along each outward displacement direction from the start. It is not a claim about all final lines at that distance.

<figure id="conjecture-figure-3" style="margin:1rem 0 1.65rem">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr));gap:.6rem">
    <img src="/public/research/se2-projective-cut/experiments/c3-a.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Schematic of the two displacement rays in and perpendicular to the turning plane">
    <img src="/public/research/se2-projective-cut/experiments/c3-b.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="On log axes the in-plane excess grows quadratically while the transverse bounds grow approximately linearly">
  </div>
  <figcaption style="margin-top:.55rem"><strong>Figure 4.</strong> The blue line is the in-plane distance excess. The orange band brackets the transverse distance excess; the upper curve is the cost of a feasible path.</figcaption>
</figure>

**How to read Figure 4.** The left sketch shows two different ways of displacing the target, not two geodesics: along the initial axis in the turning plane and along a ray perpendicular to that plane. In both tests the final line is the quarter-turn line. Reflection keeps each displayed displacement fixed and exchanges the two arrival arrows, so they cost exactly the same. The right plot compares **two target displacements**, not the price of one arrow against the other. The vertical axis subtracts the in-place quarter-turn cost, $\pi/2$, and both axes are logarithmic.

For a displacement of $0.008$, the computed in-plane excess is about $0.000069$. At the same displacement out of plane, the excess is bracketed between $0.01380$ and $0.03899$. The orange region is a bound, not an estimated distance curve. Near zero, the in-plane excess scales quadratically, while the transverse excess is bounded above and below by positive multiples of displacement. Those are two slices, not a reconstruction of the sphere.

### C4. Is a first simple spatial cusp regular for the endpoint map?

**Still open.** For a path in $\mathbb R^3\times S^2$ whose spatial trace cannot lie in a plane and that starts with positive forward speed and reaches a finite first zero of that speed with nonzero slope, the conjecture is that the endpoint map in Hamiltonian time has full rank for positive times through that zero. Such a zero is called **simple**. The spatial curve stalls and reverses there, forming a spatial cusp.

<figure id="conjecture-figure-4" style="margin:1rem 0 1.65rem">
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr));gap:.6rem">
    <img src="/public/research/se2-projective-cut/experiments/c4-a.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="Signed forward speed passes through zero at time 0.8323515">
    <img src="/public/research/se2-projective-cut/experiments/c4-b.svg" width="445" height="279" loading="lazy" decoding="async" style="width:100%;height:auto" alt="The smallest singular value remains positive at the first spatial cusp">
  </div>
  <figcaption style="margin-top:.55rem"><strong>Figure 5.</strong> The purple line on both plots marks the spatial cusp. The computed singular value there is positive; this checks one path numerically, not the general conjecture.</figcaption>
</figure>

**How to read Figure 5.** The horizontal axis is the time used by the steering equations, called Hamiltonian time, for the same nonplanar path in both panels. The left panel measures signed forward speed: zero means that the spatial trace stalls and then reverses along its heading. The right panel asks a different question: how much the full endpoint moves when we vary the initial momentum at fixed time. It plots the **smallest singular value** on a log scale: the smallest first-order endpoint change produced by a unit change in the inputs. A positive value means no nonzero variation disappears to first order.

For the computed path, the cusp is at $t\approx0.8323515$ and the smallest singular value of the five-dimensional endpoint derivative there is about $0.011377$ in the stated input units. An independent finite-difference calculation agrees with the integrated derivative. This checks one computed path at the cusp itself. At that instant the spatial speed is zero, so distance along the trace cannot serve as a smooth clock through the cusp. [Duits et al., §5.1](https://arxiv.org/html/1305.6061#S5.SS1) give numerical evidence on the forward branch.

## Where this fits in the research program
{: #research-timeline}

The [SE(2) program timeline](/mathematics/2026/10/07/se2-geodesics-research-program/#research-timeline) puts the oriented synthesis, projective Maxwell strata, and these examples in order. The [Lab timeline index](/lab/#research-timelines) links to the other programs.

## Reproducing Figure 1

The original path comes from the rotating family $C_2$: the pendulum in its equations goes all the way around instead of swinging back and forth. Its elliptic modulus $k=0.86$ sets the pendulum energy. The initial phase $\psi=-0.55K(k)$ sets where on that rotating cycle the path begins; $K(k)$ is the complete elliptic integral defined in C1. The oriented cut uses [Sachkov’s cut-time formula](https://www.numdam.org/item/COCV_2010__16_4_1018_0/). To plot the two distances, I solved for initial parameters and a travel time separately for each arrival arrow. I kept a solution only if it reached its target at or before **its own** oriented cut time. In the plotted samples, the largest numerical mismatch between a solution’s endpoint and its target was less than $8\times10^{-12}$. I located the conjugate point in the [time interval that contains the first conjugate point](/projects/proof-atlas/article/) and checked the rank loss by independently integrating the linearized Hamiltonian equations. The curves between samples are interpolated.

[Download the numerical samples (CSV)](/public/research/se2-projective-cut/one-shot-data.csv) · [Event data and competing branches](/public/research/se2-projective-cut/event-witnesses.txt).

The same-arrow rival at marker 2 comes from the [planar Maxwell reflection](https://arxiv.org/pdf/0807.4731#page=19). Run the original path backward and reflect it in the bisector of the start and arrival headings, then translate it back to the same start. At this cut the endpoint displacement is perpendicular to that bisector, so the transformation preserves the endpoint as well as both arrows. Time reversal and reflection preserve cost. Thus the purple trace at marker 2 is a different minimizing path with the same arrow, not an interpolation between targets. The orange path solves the separate opposite-arrow boundary-value problem.

</div>



