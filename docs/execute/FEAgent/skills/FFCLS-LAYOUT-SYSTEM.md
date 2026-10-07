# FE Skill — Full-Fill Constraint Layout System (FFCLS)

> **Purpose:** Build frontend interfaces as a deterministic spatial constraint system rather than a collection of independently sized components.
>
> **Core principle:** Every layer consumes the full available width and height of its parent after accounting for `padding`, `gap`, and explicit structural constraints. Loading states use the same geometry as the final UI.

---

## 1. Design Philosophy

The UI is a **recursive layout tree**:

```text
Viewport
└── Main Page Wrap
    └── Structural Section
        └── Flex/Grid Parent
            └── Child Layout
                └── Card
                    └── Content
```

Every node follows the same rules.

### Primary rules

1. **Full-fill by default**
2. **Padding defines outer boundaries**
3. **Gap defines sibling relationships**
4. **Never use margin for layout spacing**
5. **Flex/Grid defines structural sizing**
6. **Use ratios instead of arbitrary dimensions**
7. **Children stretch to available parent space**
8. **Skeleton loads before real content**
9. **Skeleton geometry must match final geometry**
10. **Avoid layout shift**
11. **Prefer one source of truth for dimensions/tokens**
12. **Do not introduce unnecessary wrapper elements**
13. **Do not hard-code major responsive dimensions**
14. **Every layout decision must be explainable from its parent constraint**

---

# 2. Layer Model

## L0 — Viewport

The application starts from the viewport:

```css
width: 100dvw;
height: 100dvh;
```

Prefer dynamic viewport units for application shells:

```css
100dvh
100dvw
```

Avoid relying on:

```css
100vh
100vw
```

when browser UI can affect viewport sizing.

---

## L1 — Main Page Wrap

The main page establishes the usable canvas.

```text
100dvw × 100dvh
        ↓
padding: 24–40px
        ↓
available content area
```

Example:

```css
.main-page {
  width: 100%;
  height: 100%;
  padding: 32px;
  box-sizing: border-box;

  display: flex;
  flex-direction: column;
  gap: 24px;
}
```

### Rules

- Must occupy the available viewport.
- Padding is allowed.
- Margin is prohibited.
- Children should normally consume the remaining available space.
- Do not create arbitrary empty space unless it is an intentional design token.

---

# 3. Main Structural Blocks

Main page children are the **structural skeleton** of the interface.

Think of them as the foundation of a building.

Examples:

```text
Header
Content
Footer
```

or:

```text
Sidebar  | Main
```

or:

```text
Primary 70% | Secondary 30%
```

Use Flex/Grid.

### Preferred

```css
.main-content {
  display: grid;
  grid-template-columns: minmax(0, 7fr) minmax(0, 3fr);
  gap: 24px;

  flex: 1 1 auto;
  min-width: 0;
  min-height: 0;
}
```

### Avoid

```css
.left {
  width: 70%;
}

.right {
  width: 30%;
}
```

The structural parent should own the relationship.

---

# 4. Full-Fill Constraint

The fundamental rule:

> A child fills the available space provided by its parent unless the child is intentionally content-sized.

For structural UI, prefer:

```css
width: 100%;
height: 100%;
min-width: 0;
min-height: 0;
```

For Flex:

```css
.child {
  flex: 1 1 0;
  min-width: 0;
  min-height: 0;
}
```

For Grid:

```css
.parent {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  grid-template-rows: minmax(0, 1fr);
}
```

### Important

`min-width: 0` and `min-height: 0` are part of the constraint system.

They prevent content's intrinsic minimum size from unexpectedly breaking the parent's geometry.

---

# 5. Width + Height Must Both Be Considered

Do not design only horizontally.

A layout is correct only when both dimensions are constrained:

```text
WIDTH
Parent available width
        ↓
padding
        ↓
gap
        ↓
child widths

HEIGHT
Parent available height
        ↓
padding
        ↓
gap
        ↓
child heights
```

Example:

```text
┌───────────────────────────────────────┐
│ padding                               │
│ ┌───────────────┐ gap ┌─────────────┐ │
│ │               │     │             │ │
│ │     7fr       │     │     3fr     │ │
│ │               │     │             │ │
│ │               │     │             │ │
│ └───────────────┘     └─────────────┘ │
│                               padding │
└───────────────────────────────────────┘
```

Both columns consume the available height.

---

# 6. Padding System

Use a small, predictable spacing scale.

Recommended foundation:

```text
4
8
12
16
20
24
32
40
48
```

Primary usage:

```text
4px   micro adjustment
8px   tight internal spacing
12px  compact component spacing
16px  standard component padding
20px  medium component/section
24px  section spacing
32px  page spacing
40px  large page spacing
48px  exceptional large spacing
```

Do not randomly invent:

```text
13px
17px
19px
23px
27px
31px
37px
```

unless there is a documented visual reason.

---

# 7. Gap System

`gap` is the standard mechanism for sibling relationships.

```css
display: flex;
gap: 16px;
```

or:

```css
display: grid;
gap: 24px;
```

Prefer:

```text
parent
├── child
├── gap
├── child
└── gap
    child
```

instead of:

```text
child
margin-right: 16px
```

### Directional gaps

Prefer:

```css
gap: 12px 16px;
```

over multiple margin declarations.

---

# 8. Margin Policy

### Default rule

> **No margin for layout.**

Do not use:

```css
margin-top
margin-right
margin-bottom
margin-left
margin
```

to construct the UI layout.

Use:

- parent `padding`
- parent `gap`
- Flex alignment
- Grid tracks
- explicit layout constraints

### Exceptions

Margin may be allowed only when it represents an external semantic behavior that cannot reasonably be expressed by the parent layout system.

Examples should be rare.

If margin appears repeatedly, the parent layout is probably wrong.

---

# 9. Recursive Container Rule

Every layout container follows the same architecture.

```text
Page
│
├── Section
│   │
│   ├── Layout
│   │   ├── Card
│   │   └── Card
│   │
│   └── Layout
│       ├── Card
│       └── Card
```

Each node may define:

```text
width
height
padding
gap
display
direction
alignment
grid ratio
flex ratio
```

A child should not compensate for a badly configured parent.

### Bad

```text
Parent is too small
↓
Child adds negative margin
↓
Another child uses magic width
↓
Responsive breakpoint patches the result
```

### Good

```text
Parent defines available space
↓
Grid/Flex divides space
↓
Children fill their allocation
↓
Content adapts inside the child
```

---

# 10. Component/Card Rules

Cards are containers, not arbitrary rectangles.

Preferred:

```css
.card {
  display: flex;
  flex-direction: column;

  width: 100%;
  height: 100%;

  min-width: 0;
  min-height: 0;

  padding: 16px;
  gap: 12px;

  box-sizing: border-box;
}
```

The card's internal hierarchy should also use `gap`.

```text
Card
├── Header
│   ├── Title
│   └── Action
│
├── Content
│
└── Footer
```

No margin chain.

---

# 11. Content Sizing

Not everything must literally stretch.

Distinguish between:

### Structural elements

Should fill:

```text
Page
Section
Grid
Panel
Card
Content area
Table
Chart
```

### Intrinsic elements

May remain content-sized:

```text
Icon
Badge
Button
Short label
Avatar
Tag
```

The rule is:

> **Structural containers fill. Intrinsic controls size to their content unless the design explicitly requires otherwise.**

---

# 12. Text Hierarchy

Typography must follow the spatial hierarchy.

Recommended starting scale:

```text
Display       32–40px
Page Title    24px
Section       20px
Body          14–16px
Small         12–13px
Caption       11–12px
```

A standard page title:

```css
font-size: 24px;
line-height: 1.2;
```

Do not make every text element large.

Hierarchy must be visually obvious.

---

# 13. Skeleton-First Rendering

Skeleton is a **system-level rendering state**, not an afterthought.

Required flow:

```text
Route / View
    ↓
Layout mount
    ↓
Skeleton geometry
    ↓
Data request
    ↓
Data resolved
    ↓
Real content
```

Never wait for data before establishing the layout.

---

# 14. Skeleton Geometry Must Equal Real Geometry

The skeleton must preserve:

- width
- height
- padding
- gap
- grid ratio
- flex allocation
- text block height
- card dimensions
- chart/table region
- major alignment

Example:

```text
REAL                         SKELETON

┌───────────────────┐       ┌───────────────────┐
│ Page title        │       │ █████████         │
│                   │       │                   │
│ ┌───────┐ ┌─────┐ │       │ ┌───────┐ ┌─────┐ │
│ │ Chart │ │ KPI │ │       │ │ █████ │ │ ███ │ │
│ │       │ │     │ │       │ │ █████ │ │ ███ │ │
│ └───────┘ └─────┘ │       │ └───────┘ └─────┘ │
└───────────────────┘       └───────────────────┘
```

Do not create:

```text
Skeleton = tiny placeholder
Data = completely different layout
```

That causes layout shift.

---

# 15. Skeleton Should Be Composed From Real Layout Components

Prefer:

```text
PageLayout
├── Header
├── ContentGrid
│   ├── ChartPanel
│   └── MetricsPanel
└── Footer
```

with:

```text
PageLayout
├── HeaderSkeleton
├── ContentGridSkeleton
│   ├── ChartSkeleton
│   └── MetricsSkeleton
└── FooterSkeleton
```

The skeleton should reuse the same structural constraints.

Avoid creating a completely separate skeleton layout.

---

# 16. Layout Stability

The following are considered defects:

```text
Data loads
↓
card grows
↓
grid moves
↓
page jumps
```

or:

```text
Skeleton
100px height

Real component
300px height
```

Prefer reserved geometry:

```text
Skeleton
300px allocation

Real component
300px allocation
```

---

# 17. Flex Rules

For major structural Flex layouts:

```css
.parent {
  display: flex;
  min-width: 0;
  min-height: 0;
}

.child {
  flex: 1 1 0;
  min-width: 0;
  min-height: 0;
}
```

When direction changes:

```css
flex-direction: column;
```

Do not rely on intrinsic content to determine the structural dimensions.

---

# 18. Grid Rules

Use Grid when the relationship is two-dimensional.

Preferred:

```css
grid-template-columns:
  minmax(0, 7fr)
  minmax(0, 3fr);
```

For equal regions:

```css
grid-template-columns:
  repeat(2, minmax(0, 1fr));
```

For rows:

```css
grid-template-rows:
  minmax(0, 1fr)
  minmax(0, 2fr);
```

Avoid fixed pixel tracks for major responsive areas unless the dimension is intentionally fixed.

---

# 19. Avoid Overflow Bugs

Every nested flex/grid container should be evaluated for:

```css
min-width: 0;
min-height: 0;
```

For scrollable regions:

```css
overflow: auto;
```

The scroll should occur at the correct structural layer.

Do not allow a child to increase the entire page height accidentally.

---

# 20. Responsive Behavior

Responsive design must modify the constraint system rather than patch individual components.

Desktop:

```text
7fr / 3fr
```

Tablet:

```text
1fr / 1fr
```

Mobile:

```text
1fr
```

Example:

```css
.layout {
  display: grid;
  grid-template-columns: minmax(0, 7fr) minmax(0, 3fr);
  gap: 24px;
}

@media (max-width: 900px) {
  .layout {
    grid-template-columns: minmax(0, 1fr);
  }
}
```

Do not create dozens of component-specific breakpoint hacks.

---

# 21. Responsive Padding

Page padding may scale by breakpoint.

Example:

```text
Desktop  32–40px
Tablet   24px
Mobile   16px
```

Keep the spacing tokenized.

Do not independently tune every component.

---

# 22. Box Sizing

Global foundation:

```css
*,
*::before,
*::after {
  box-sizing: border-box;
}
```

This makes:

```text
width
+
padding
+
border
```

remain inside the declared box.

---

# 23. Preferred CSS Architecture

Use design tokens.

```css
:root {
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-7: 32px;
  --space-8: 40px;

  --page-padding: 32px;
  --section-gap: 24px;
  --component-padding: 16px;
  --component-gap: 12px;
}
```

The exact values may change per product, but the relationship must remain centralized.

---

# 24. No Magic Numbers

Bad:

```css
width: calc(100% - 37px);
top: 19px;
margin-left: 27px;
height: 463px;
```

Good:

```css
width: 100%;
padding: var(--component-padding);
gap: var(--component-gap);
```

Or:

```css
grid-template-columns: minmax(0, 7fr) minmax(0, 3fr);
```

If a number appears repeatedly, promote it to a token.

---

# 25. DOM Wrapper Discipline

Do not create wrappers only because a visual effect was convenient.

Every wrapper should have a reason:

```text
layout
semantic grouping
interaction
scroll boundary
styling boundary
accessibility
```

Avoid:

```text
div
└── div
    └── div
        └── div
            └── actual content
```

unless each layer has a structural responsibility.

---

# 26. Layout Contract

Every component should have a clear contract.

Example:

```text
DashboardPanel

INPUT
- parent provides available width/height

OWNS
- internal padding
- internal gap
- header/content/footer arrangement

DOES NOT OWN
- external margin
- page positioning
- sibling spacing
- global page padding
```

This prevents components from fighting their parents.

---

# 27. Parent Owns Relationships

A parent owns how its children relate.

```text
Parent
├── child A
├── gap
└── child B
```

Child A should not decide:

```text
"I need 24px margin because B is next to me."
```

The parent decides:

```css
gap: 24px;
```

This creates deterministic composition.

---

# 28. Child Owns Internal Relationships

Inside a card:

```text
Card
├── Header
├── gap
├── Content
└── Footer
```

The card owns:

```css
padding
gap
```

The parent outside the card owns:

```css
gap
```

This creates clean separation of responsibility.

---

# 29. Structural Ratio Rule

When a parent distributes available space:

```text
7 : 3
5 : 5
2 : 3 : 5
1 : 1 : 1
```

represent the relationship directly.

Example:

```css
grid-template-columns:
  minmax(0, 7fr)
  minmax(0, 3fr);
```

Do not convert ratios into arbitrary pixel values.

---

# 30. Height Strategy

Avoid fixed heights for major responsive containers.

Prefer:

```css
height: 100%;
min-height: 0;
flex: 1 1 auto;
```

or:

```css
grid-template-rows: minmax(0, 1fr);
```

Fixed heights are appropriate only when the design explicitly requires a fixed dimension.

Examples:

```text
toolbar
button
input
avatar
icon
```

Major page sections should generally derive their height from the parent constraint.

---

# 31. Scroll Boundary Rule

A scroll area must have a defined constrained height.

Correct:

```text
Page
└── Content Area
    └── Scroll Container
```

Example:

```css
.page {
  display: flex;
  flex-direction: column;
  min-height: 0;
}

.content {
  flex: 1 1 auto;
  min-height: 0;
  overflow: auto;
}
```

Do not accidentally make the entire document scroll when only an inner panel should scroll.

---

# 32. Visual Density

The system should feel dense but not cramped.

Typical starting values:

```text
Page padding       24–40
Section gap        20–24
Component padding  12–16
Component gap      8–16
Text gap            4–12
```

Adjust based on hierarchy, not randomly.

---

# 33. Border Radius

Keep radius restrained unless the product visual language explicitly requires rounded surfaces.

Default:

```text
0–4px
```

Do not turn every component into a pill or oversized rounded card.

---

# 34. Implementation Order

When implementing a new page:

### Step 1 — Establish viewport

```text
100dvw × 100dvh
```

### Step 2 — Establish page padding

```text
24–40px
```

### Step 3 — Establish structural layout

```text
Flex/Grid
```

### Step 4 — Establish ratios

```text
7fr / 3fr
```

### Step 5 — Establish structural gaps

```text
20–24px
```

### Step 6 — Establish component padding

```text
12–16px
```

### Step 7 — Establish child gaps

```text
8–16px
```

### Step 8 — Establish typography

```text
Title ≈ 24px
```

### Step 9 — Implement skeleton

Same geometry as real UI.

### Step 10 — Implement real content

Do not alter structural geometry unnecessarily.

---

# 35. Self-Audit Checklist

Before declaring a page complete, inspect it from outside → inside.

## Level 1 — Viewport

- ☐ Not done - Uses `100dvw` / `100dvh` appropriately
- ☐ Not done - No accidental document overflow
- ☐ Not done - No viewport-dependent layout hacks

## Level 2 — Page

- ☐ Not done - Page fills available space
- ☐ Not done - Page padding is tokenized
- ☐ Not done - No margin-based layout

## Level 3 — Structural Layout

- ☐ Not done - Flex/Grid owns relationships
- ☐ Not done - Ratios are explicit
- ☐ Not done - Children fill allocated space
- ☐ Not done - `min-width: 0`
- ☐ Not done - `min-height: 0`

## Level 4 — Components

- ☐ Not done - Component uses internal padding
- ☐ Not done - Component uses gap
- ☐ Not done - No sibling margin hacks
- ☐ Not done - No arbitrary major dimensions

## Level 5 — Content

- ☐ Not done - Text hierarchy is clear
- ☐ Not done - Intrinsic elements remain content-sized where appropriate
- ☐ Not done - Structural content fills its region

## Level 6 — Loading

- ☐ Not done - Skeleton appears first
- ☐ Not done - Skeleton uses real layout geometry
- ☐ Not done - No major layout shift
- ☐ Not done - Loading state does not create a second layout architecture

## Level 7 — Responsive

- ☐ Not done - Desktop constraint works
- ☐ Not done - Tablet constraint works
- ☐ Not done - Mobile constraint works
- ☐ Not done - Breakpoints change structure rather than patch symptoms

---

# 36. Anti-Patterns

Never casually introduce:

```css
margin-top: 13px;
margin-left: 27px;
width: 438px;
height: 217px;
top: 31px;
left: 14px;
```

Do not solve layout problems by accumulating overrides:

```css
@media (...) {
  ...
}

@media (...) {
  ...
}

@media (...) {
  ...
}
```

If many patches are necessary, inspect the parent constraint first.

---

# 37. Debugging Protocol

When a layout is wrong, debug from the outside inward.

```text
1. Viewport
2. Page wrapper
3. Parent dimensions
4. Parent padding
5. Parent gap
6. Flex/Grid tracks
7. Child min-size
8. Child padding
9. Child gap
10. Content
```

Never start by randomly changing the child.

Ask:

> **Which parent constraint is wrong?**

Most layout defects originate one or more levels above the visible defect.

---

# 38. Golden Rule

When deciding how to implement any new UI:

```text
Can the parent define this relationship?
        ↓
YES → put it in the parent
NO
 ↓
Can Flex/Grid define it?
        ↓
YES → use Flex/Grid
NO
 ↓
Can padding/gap define it?
        ↓
YES → use padding/gap
NO
 ↓
Use the smallest explicit constraint necessary
```

Never begin with absolute positioning or arbitrary dimensions.

---

# 39. Definition of Done

A frontend page is considered structurally complete when:

```text
Viewport
  ↓
Page
  ↓
Structural layout
  ↓
Component layout
  ↓
Card/content
```

forms a coherent constraint tree where:

- width is explainable
- height is explainable
- spacing is explainable
- ratios are explainable
- responsive behavior is explainable
- loading geometry is explainable
- no margin hacks are required
- no unexplained magic numbers remain
- skeleton and real content share the same geometry

## Final principle

> **Do not position elements. Define the space, define the relationships, and let the elements fill the constraints.**

The frontend should behave like a **deterministic spatial system**, not a pile of individually patched rectangles.


---

# 40. Strict Token System — Maximum 5–6 Values Per Category

This system is intentionally **strict**.

Do not allow every component to invent its own spacing, color, typography, animation, radius, or sizing values.

Each token category has a **small finite vocabulary**, normally no more than **5–6 tokens**.

The token definitions are the **Single Source of Truth (SSOT)**.

### Example

```css
:root {
  /* Spatial */
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 24px;
  --space-6: 32px;

  /* Text */
  --text-1: 12px;
  --text-2: 14px;
  --text-3: 16px;
  --text-4: 20px;
  --text-5: 24px;
  --text-6: 32px;

  /* Motion */
  --motion-1: 120ms;
  --motion-2: 180ms;
  --motion-3: 240ms;
  --motion-4: 350ms;
  --motion-5: 500ms;

  /* Radius */
  --radius-1: 0px;
  --radius-2: 2px;
  --radius-3: 4px;
  --radius-4: 8px;
  --radius-5: 12px;

  /* Color */
  --color-1: ...;
  --color-2: ...;
  --color-3: ...;
  --color-4: ...;
  --color-5: ...;
  --color-6: ...;
}
```

The exact values are product decisions. The **finite-token principle is mandatory**.

---

# 41. Zero Raw Pixel Values in Component CSS

After the token layer has been defined, component and layout CSS must not contain arbitrary pixel values.

### Forbidden

```css
.card {
  padding: 17px;
  gap: 13px;
  font-size: 15px;
  border-radius: 5px;
  transition-duration: 280ms;
}
```

### Required

```css
.card {
  padding: var(--space-4);
  gap: var(--space-3);
  font-size: var(--text-3);
  border-radius: var(--radius-3);
  transition-duration: var(--motion-3);
}
```

### Rule

> **Raw `px` values may exist only inside the centralized token/foundation layer.**

Component CSS references tokens only.

This prevents token drift and makes global visual changes deterministic.

---

# 42. Token Categories Are Closed Sets

Do not continuously add:

```text
--space-7
--space-8
--space-9
--space-10
...
```

because one component needs a special value.

If a component cannot fit the existing token system, first ask:

1. Is the component structurally wrong?
2. Is the parent constraint wrong?
3. Is an existing token appropriate?
4. Can the component be resized through Flex/Grid?
5. Is the requirement genuinely global enough to justify a new token?

A new token should be a **system-level decision**, not a component-level convenience.

---

# 43. Recommended Token Categories

Keep the design vocabulary deliberately small.

```text
SPACING        ≤ 6
PADDING        ≤ 6
GAP            ≤ 6
TEXT SIZE      ≤ 6
LINE HEIGHT    ≤ 6
COLOR          ≤ 6 per semantic family
RADIUS         ≤ 5–6
MOTION         ≤ 5–6
OPACITY        ≤ 5–6
SHADOW         ≤ 5–6
Z-INDEX        ≤ 5–6
```

Not every category needs six values.

A category may intentionally contain fewer.

### Important

`padding` and `gap` may share the same spatial token scale.

Do not create separate variables merely to rename identical values.

For example:

```css
--space-1
--space-2
--space-3
--space-4
--space-5
--space-6
```

can serve:

```css
padding
gap
inset
offset
```

when semantically appropriate.

---

# 44. Semantic Colors, Not Component Colors

Colors should describe **meaning**, not components.

Prefer:

```css
--color-bg
--color-surface
--color-text
--color-muted
--color-accent
--color-danger
```

or an equivalent finite semantic system.

Avoid:

```css
--card-blue
--sidebar-blue
--button-blue
--header-blue
```

The same semantic color may be used by multiple components.

This is one of the intentional exceptions to strict component isolation.

---

# 45. Viewport Constraint Tokens

The viewport itself may be treated as a first-class design constraint.

The correct concept is not merely "screen size"; it is the **application viewport constraint** and, when required, its **maximum design canvas**.

Example:

```css
:root {
  --viewport-width: 100dvw;
  --viewport-height: 100dvh;

  --viewport-max-width: ...;
  --viewport-max-height: ...;
}
```

Then the application shell can define a maximum design canvas when the product requires one:

```css
.app-shell {
  width: min(100dvw, var(--viewport-max-width));
  height: min(100dvh, var(--viewport-max-height));
}
```

### Terminology

Use these terms:

- **Viewport** — the currently available browser viewport.
- **Viewport unit** — `dvw`, `dvh`, etc.
- **Maximum application canvas** — the largest layout area the design intentionally supports.
- **Content area** — viewport/canvas after page padding.
- **Available space** — the space remaining after parent constraints, padding and gaps.

Do not confuse the maximum application canvas with the physical maximum screen resolution.

---

# 46. No Arbitrary Static Dimensions

Outside the token/foundation layer, do not use arbitrary:

```css
width: 438px;
height: 271px;
top: 37px;
left: 19px;
padding: 13px;
gap: 27px;
```

Major dimensions should come from:

```text
100dvw
100dvh
%
fr
flex
minmax()
clamp()
token references
intrinsic content
```

The goal is not "never use pixels anywhere".

The goal is:

> **Never let an individual component invent a pixel value.**

The foundation defines the finite system. Components consume it.

---

# 47. Component Identity — No Accidental Style Coupling

Large structural blocks and small components must have **explicit identity**.

Do not create generic classes that accidentally couple unrelated areas.

### Bad

```html
<div class="box">
  ...
</div>

<div class="box">
  ...
</div>
```

Then later:

```css
.box {
  padding: var(--space-4);
}
```

Changing one visual role unexpectedly changes another.

### Better

```html
<div class="page-01__panel-a">
  ...
</div>

<div class="page-01__panel-b">
  ...
</div>
```

or use explicit component identities:

```text
page-dashboard-01
section-dashboard-01
panel-dashboard-01-a
card-dashboard-01-a-01
```

The exact naming convention may differ, but it must be deterministic.

---

# 48. Deterministic Naming Convention

Every structural node should have a predictable identifier.

Recommended pattern:

```text
[scope]-[page]-[layer]-[sequence]-[role]
```

Example:

```text
app-dashboard-main
page-dashboard-01
section-dashboard-01
layout-dashboard-01
panel-dashboard-01-a
card-dashboard-01-a-01
card-dashboard-01-a-02
```

For nested elements:

```text
card-dashboard-01-a-01-header
card-dashboard-01-a-01-title
card-dashboard-01-a-01-content
card-dashboard-01-a-01-action
```

The naming system should make the ownership hierarchy obvious.

---

# 49. Do Not Reuse Large Structural Classes

A major rule:

> **Do not reuse a class belonging to a specific large layout block for another unrelated block.**

Bad:

```css
.dashboard-main { ... }
```

then reusing it for:

```text
settings-main
analytics-main
profile-main
```

because they happen to look similar today.

That creates hidden coupling.

Instead:

```text
dashboard-main
settings-main
analytics-main
profile-main
```

Each structural region owns its own identity.

---

# 50. Do Not Reuse Small Component Classes Accidentally

Avoid:

```css
.small-card {}
```

being reused simply because two components currently have similar geometry.

Prefer:

```text
dashboard-card-01
analytics-card-03
settings-card-02
```

if they are structurally independent.

However, do not duplicate truly universal primitives.

---

# 51. Explicit Common-Primitives Exception

Some things are intentionally reusable.

These are **system primitives**, not page-specific layouts.

Examples:

```text
Stack
Inline
Grid
ScrollArea
Icon
Button
Input
Text
Skeleton
Divider
FocusRing
VisuallyHidden
```

These may be shared because their contract is explicitly generic and stable.

The rule is:

> **Reuse primitives because their contract is common — not because their current appearance happens to match.**

---

# 52. Structural Classes vs Utility Classes

Prefer a small set of stable system primitives over an enormous utility-class vocabulary.

Do not create hundreds of classes such as:

```text
mt-13
ml-17
gap-19
w-438
h-271
```

This violates the constraint philosophy.

Instead:

```text
component owns structure
parent owns relationship
tokens own values
```

---

# 53. ID vs Class

Use `id` or deterministic class names for **identity**, not as a mechanism for arbitrary styling specificity.

Recommended:

```html
<section
  id="page-dashboard-section-01"
  class="page-dashboard-section-01">
</section>
```

The exact implementation may use IDs, classes, data attributes, or component-scoped selectors.

The critical requirement is:

> **Every structural region must have unambiguous ownership and naming.**

Avoid relying on generic selectors such as:

```css
.card div {}
section > div {}
.container .item {}
```

These create implicit coupling.

---

# 54. Selector Scope

Prefer:

```css
#page-dashboard-01 .card-dashboard-01-a-01 {}
```

or component-scoped equivalent.

Avoid global styling such as:

```css
.card {}
.header {}
.content {}
.item {}
.title {}
```

unless the selector represents an intentionally global primitive.

A page-specific change must not unexpectedly alter another page.

---

# 55. SSOT Hierarchy

The system should have a clear ownership chain:

```text
Design Tokens
      ↓
Foundation
      ↓
Global Primitives
      ↓
Page Structure
      ↓
Component Structure
      ↓
Content
```

Not:

```text
Page A overrides Page B
Page B overrides Card
Card overrides token
Mobile overrides desktop
!important fixes everything
```

The latter indicates architecture drift.

---

# 56. Change Isolation Rule

Before changing a class/token, determine its blast radius.

A useful classification:

```text
TOKEN
↓
May intentionally affect the entire system

PRIMITIVE
↓
May affect all consumers of that primitive

PAGE STRUCTURE
↓
Should affect only that page/feature

COMPONENT INSTANCE
↓
Should affect only that instance
```

Do not modify a broad class to fix a local problem.

If only one block is wrong, fix that block.

---

# 57. No Hidden Global Coupling

Avoid selectors such as:

```css
main > div > div {}
```

or:

```css
.page div {}
```

or:

```css
.card p {}
```

when the selector accidentally captures unrelated descendants.

Every important style should have an explicit ownership boundary.

---

# 58. Layout ID Map

For complex pages, maintain a structural map.

Example:

```text
PAGE-DASHBOARD-01
│
├── HEADER-01
│
├── BODY-01
│   ├── PANEL-A
│   │   ├── CARD-A01
│   │   └── CARD-A02
│   │
│   └── PANEL-B
│       ├── CARD-B01
│       └── CARD-B02
│
└── FOOTER-01
```

This makes visual debugging and automated auditing significantly easier.

---

# 59. Naming Is Part of the Design System

Naming is not merely developer preference.

A correct name communicates:

```text
who owns this node?
what layer is it?
what is its sequence?
what is its role?
```

If a developer cannot determine where a block belongs from its name, the naming system is insufficient.

---

# 60. Strict FE Audit — Token Compliance

Before completion, search the codebase for raw dimensions.

Audit for:

```text
px
rem
em
vh
vw
```

Then classify each occurrence.

### Allowed

```text
Token definitions
Viewport definitions
Explicit third-party/API requirements
Browser/platform constraints
```

### Not allowed

```text
Component padding
Component gap
Component width
Component height
Typography
Animation duration
Border radius
Arbitrary offsets
Responsive patches
```

The objective is:

> **Zero unexplained hard-coded visual values outside the foundation/token layer.**

---

# 61. Strict FE Audit — Naming Compliance

For every structural node:

- ☐ Not done - Has deterministic identity
- ☐ Not done - Has clear ownership
- ☐ Not done - Does not reuse an unrelated structural class
- ☐ Not done - Does not depend on generic descendant selectors
- ☐ Not done - Does not leak styles into unrelated pages
- ☐ Not done - Common primitives are explicitly identified as reusable
- ☐ Not done - Page-specific styling remains page-specific

---

# 62. Strict FE Audit — Token Compliance

For every visual value:

```text
Spacing      → token
Padding      → token
Gap          → token
Text size    → token
Line height  → token
Color        → semantic token
Radius       → token
Animation    → token
Opacity      → token
Shadow       → token
```

If a value cannot map to an existing token, do not immediately create a new one.

First challenge the implementation.

---

# 63. Final Architecture

The complete system is therefore:

```text
FFCLS
│
├── Viewport Constraint
│   ├── 100dvw
│   ├── 100dvh
│   └── optional max application canvas
│
├── Finite Token System
│   ├── ≤ 5–6 spacing values
│   ├── ≤ 5–6 text values
│   ├── ≤ 5–6 motion values
│   ├── ≤ 5–6 radius values
│   ├── ≤ 5–6 semantic color values/family
│   └── other categories remain finite
│
├── Full-Fill Layout
│   ├── width
│   ├── height
│   ├── flex
│   └── grid
│
├── Spatial Rules
│   ├── padding only
│   └── gap only
│
├── Proportional Sizing
│   ├── fr
│   ├── flex
│   ├── minmax()
│   └── intrinsic sizing
│
├── Skeleton First
│   └── identical structural geometry
│
├── Naming / Identity System
│   ├── deterministic IDs/classes
│   ├── explicit ownership
│   └── isolated page structures
│
└── Reuse Policy
    ├── reuse stable primitives
    └── do not reuse unrelated structural classes
```

---

# 64. Ultimate Rule

The entire frontend should obey this equation:

```text
UI
=
Constraints
+
Finite Tokens
+
Explicit Ownership
+
Deterministic Naming
+
Full-Fill Layout
+
Skeleton-First Rendering
```

Or more practically:

> **The parent defines the space.**
>
> **The parent defines the relationship.**
>
> **The token system defines the values.**
>
> **The child fills the space it is given.**
>
> **The component owns only its internal structure.**
>
> **The skeleton owns the same geometry as the final content.**
>
> **Every structural element has explicit identity.**
>
> **Common primitives are reusable; feature-specific structures are isolated.**
>
> **No component invents its own visual numbers.**

This is the governing philosophy of the FFCLS frontend skill.
