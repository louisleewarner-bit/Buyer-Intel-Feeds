# Game narrative

For Ichor, Stir the Pot and new games: small teams, where story serves play. Research sources were read through search summaries (GDC talks, Game Developer, Emily Short and Sam Kabo Ashwell on narrative structure, Supergiant on Hades, Stardew Valley analyses), so treat any quotation as unverified. Louis's own patterns in story-shapes.md (the roster, the year with a deadline, relationship ladders, fork endings) take precedence over the generic ones here.

## The principle
When story is secondary to play, write **many small repeatable units tied to the play loop**, not one long plot. Every session should give the player at least one new line. Spend effort on personality and keep the save-the-world plot simple.

## Templates by genre

**Fighting game or arcade roster** (Ichor):
- Per character:
  - joke tag line;
  - bio: one or two plain sentences on how they play (match the roster; the existing Ichor blurbs are one or two sentences);
  - arcade prologue;
  - one named rival with a pre-fight exchange;
  - 3 to 5 universal win quotes or taunts;
  - an ending (Ichor's two-beat deed and aftermath).
- Write specific quotes only for the rival and for pairings that carry meaning (Hera and Zeus). A full N×N matrix of lines only works for tiny rosters.
- Tie voice to play: a grappler talks about holding on, a zoner about distance. Text and mechanics should agree.
- Endings show the character getting, or failing to get, the want from their bio, in their own register. Optionally, endings seed a shared canon that a true ending or final boss pays off (Ichor's Chaos).

**Cosy or life sim** (Stir the Pot):
- Hub (the shop, the village) and spokes (the regulars).
- Each regular has a ladder of 4 to 5 heart rungs (Louis's ladder shape), plus ambient lines keyed to season, weather, day and rung, plus reactions to events (the fair, the storm, the exposé).
- One meter for the main pressure (suspicion), and fork endings on its state.

**Roguelite or run-based:** attach a line to each reward and each death, so every run counts.

## Branching without explosion
- **Branch-and-bottleneck:** choices fork briefly and rejoin at the next beat. Remember the difference as a flag for one later callback line.
- **Storylets:** short scenes unlocked by tracked values (one integer per relationship, plus a few true/false flags).
- **Choices change flavour and one value, not the plot.** Cover the main player attitudes (kind, blunt, joking).
- **Keep a trigger table from day one:** line, speaker, conditions, priority, play-once. Supergiant reported that tracking connections got hard as the content grew.

## Text types
- **Barks and taunts** must survive repetition. Keep them short and attitude-first; save the long jokes for rarely seen slots (endings, rival intros). Draft many and keep the best few.
- **Item, stage and lore text:** move exposition into optional text the player pulls (items, stage flavour, codex unlocks), never an opening crawl. Item text can record what a character *believes*, not only facts.
- **Environmental story:** stage backgrounds and before/after states can carry the premise without dialogue. For arcade games this is the cheapest storytelling.
- **System copy** (tooltips, achievements) stays literal. Flavour goes in names, never in the rule text (see Mark-of-Cain's game-text rules).

## Pitfalls and checks
- **Swap test:** any line that could move to another character unchanged gets rewritten (Louis's rule in Mark-of-Cain).
- **Ludonarrative harmony:** does the moveset, win condition and ending match the bio? A gentle character who wins by brutal KO needs a framing reason.
- **Close every arc you open.** Raised conflicts with no payoff read as flaws; Stardew is criticised for exactly this.
- **Lore dumps:** if exposition is unavoidable, make the player pull it, as a reward.

## Game story bible: the minimum
Use templates/bible.md, adding for games:
- a roster sheet (want, flaw, voice, sample lines, play archetype, rival, relationships, ending summary);
- locations and stages;
- the trigger and line table;
- canon status for each ending (canon, alternate, joke).
Log every fact a line asserts, so later bios and endings don't contradict it.

## Checklist before handing over
- Every character has want, voice, rival and ending, and passes the swap test.
- Every session gives at least one new line.
- Every branch rejoins.
- Every opened arc closes.
- Text matches play.
- The trigger table exists.
- Canon is logged.
