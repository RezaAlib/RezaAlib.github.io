# Master prompt for article card images (Gemini)

Used for the "Writing for Practitioners" cards on the home page. Paste the
fixed part and the article block together into a new Gemini chat. Change only
the article block for each new piece. For more options, send the follow-up
line at the bottom in the same chat.

Why it is built this way:

- The media and colour menus come from a survey of about 140 HBR.org article
  images (portraits of real people excluded), December 2026. Rough shares:
  photography of all kinds 43% (still life, staged surreal scenes,
  documentary, pattern), illustration 28% (flat vector only 14%), 3D renders
  14%, photo collage 9%, abstract 6%.
- Google's guidance for Gemini image models: describe the scene in sentences
  rather than keywords, state the aspect ratio, and say what you want rather
  than what you do not want. Hence "wordless" and "blank screens" instead of
  a long list of bans.
- Gemini's image models reason about the prompt before drawing, so asking it
  to weigh three metaphors and then pick a medium works better than naming
  the medium ourselves.

---

## Fixed part (do not change)

Create an image: a 16:9 widescreen editorial picture for a short article
written for managers, in the spirit of the art that accompanies Harvard
Business Review articles. It will be shown as a small card on a website,
about 320 by 180 pixels, so it has to read at a glance.

How these pictures work. Each one carries a single idea through a single
visual metaphor, usually an ordinary object or scene doing something
unexpected, so a reader gets the point in a second and is a little
delighted. The idea comes first; medium and colour are chosen to serve it.
You are free to use any medium HBR uses:

- conceptual still-life photography: one everyday object, studio lit on a
  seamless backdrop, altered or arranged to carry the idea
- surreal staged photography: a believable real scene with one impossible
  element
- 3D render: sculpted objects in clay, glass, plastic or paper, soft light,
  playful or precise
- photo collage: black-and-white photo cut-outs, halftone dots, torn paper
  and flat shapes of colour
- flat editorial illustration with a fine grain texture
- painterly illustration: gouache, airbrushed gradients, cinematic light
- retro print styles: risograph, mid-century modern, comic line art,
  engraving
- pattern and repetition: many identical things in a grid, one of which
  differs
- documentary, aerial or architectural photography
- abstract texture or light

Colour is your choice too. HBR pictures range across:

- one bold, saturated background colour behind the subject (yellow,
  turquoise, hot pink, green and so on)
- soft pastels or a gentle two-tone gradient
- white, grey or black and white with a single accent colour
- full-spectrum multicolour held together by a plain background
- duotone, or two or three printing inks
- dark and cinematic, lit by one light source
- natural photographic colour

Pick whichever combination makes this article's metaphor clearest and most
striking. Flat vector art and any one fixed palette are options, not
defaults.

Composition: one focal subject, large enough to read at thumbnail size, with
generous empty space around it, roughly a third of the frame. Keep the
subject inside the central 80 percent of the frame so a slight crop does not
cut it. Keep the background simple.

The picture is wordless: every screen, sign, page and label is blank or shows
only abstract shapes and colour. Objects are generic and unbranded; a phone
is a plain dark rectangle with no app icons. People appear only as hands,
small figures, silhouettes or figures seen from behind, never as a
recognisable face. Steer clear of stock-photo clichés such as handshakes,
light bulbs, chess pieces, glowing brains and globes wrapped in network
lines, and of literal scenes of people looking at phones or laptops.

Before you create the image, think of three different metaphors for the idea
below. Keep the one that is most surprising while still instantly clear to a
busy reader, then choose the medium and colour approach that suit it best.
Write one line naming the metaphor, the medium and the colour approach, then
generate the image.

## Article block (change for each article)

Title: [article title]
Outlet and year: [outlet, year]
Core finding in one sentence: [plain-language finding]
Key ideas: [three to five words or short phrases]
The tension worth showing: [the surprise or trade-off a manager should take
away]
Leave out for this article (optional): [anything specific to avoid]

## Follow-up line for another option (same chat)

Make another image for the same article, following the same rules. Start
from a new metaphor with a different structure, not the same scene redrawn
with other objects, and use a medium family and colour approach different
from every image so far in this chat.

Lessons from the first test (9 December 2026, six images):

- Gemini varied the medium and palette freely, as intended: 3D clay, photo
  collage, still-life photography, painterly and so on.
- The metaphor varied much less. Five of six images showed one source
  feeding three containers that react differently, because "The tension
  worth showing" line describes exactly that. The tension line steers the
  metaphor more than anything else, so write a different tension when you
  want a different kind of picture.
- Asked to show "culture", Gemini reached for folk ornament and, once, a
  religious-looking symbol. The "Leave out" line now asks it not to.

---

## Article blocks already written

### IE Insights, 2024

Title: One Story Doesn't Fit All for Platforms' Complementors
Outlet and year: IE Insights, 2024
Core finding in one sentence: When Instagram introduced Stories, posts that
disappear after a day, influencers posted fewer regular posts, yet the posts
they did share drew more engagement, and how strong this shift was depended
on the cultural make-up of each influencer's audience.
Key ideas: a new platform feature, creators adapting, fewer but stronger
posts, ephemeral content, audiences from different cultures
The tension worth showing: the same feature, launched everywhere at once,
plays out differently from one audience to another; one size does not fit
all.
Leave out for this article: national dress, folk ornament and religious
symbols as shorthand for culture; show difference through shape, rhythm,
texture or colour instead.

Alternative tension for a different kind of picture: once creators could
post Stories that vanish, they put out fewer lasting posts, and each of
those posts drew more attention; less became more.

### Knowledge@HEC, 2023

Title: Using Innovations in Social Media for More Engagement? Be Aware of
Cultural Differences
Outlet and year: Knowledge@HEC, 2023
Core finding in one sentence: A new feature does not lift engagement
everywhere; audiences in different cultures responded to Instagram Stories
differently, which platforms should weigh before a global rollout.
Key ideas: innovation rollout, engagement, cultural differences, global
platforms, social media stories
The tension worth showing: an identical innovation meets different cultures
and produces different results, so a global launch needs local judgement.
Leave out for this article: national dress, folk ornament and religious
symbols as shorthand for culture; show difference through shape, rhythm,
texture or colour instead.
