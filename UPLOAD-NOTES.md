# Upload to penelopebowling7-debug/JennaPene_FitGirls (branch: main)

Drop these files into the repo root, replacing the existing ones (22 files as of Batch 28, still 22 in Batch 37, including the icon PNGs, tabata.js and coach-voice.json).

## Batch 71: Easy Monday for Week 29 (20 Dec 2026), pj-fitness-v56
- **Week 29 Mon 21 Dec** is now Easy Monday: Walk, Legs + Core. No bars, cables, overhead, jumping, planks or crunches. Replaces Upper Express for this week only; the original is in commit c59e7b2.

## Batch 70b (13 Dec): voice variety for Weeks 28 to 30
- **timer-voice.json** — varied takes for every Week 28 to 30 timer line. **coach-voice.json** — varied takes for all 45 Tabata moves in Weeks 28 to 30. **sw.js** — pj-fitness-v55.

## Batch 70 (13 Dec): Weeks 28, 29 and 30
Pene: Week 27 had a missed session or two, so Week 28 holds steady (Week 27 weights). Weeks 29 and 30 are lighter holiday weeks (about 30 to 35 min, 4 sessions plus an optional Saturday; Christmas Day, Boxing Day and New Year's Day off). Jenna's and Ax's days aren't known yet, so this is the baseline: Ax lines on cards that use the Smith or Olympic bar, and Ax slots into Jenna's spot on the timers.
- **Week 28, Mon 14 to Sat 19 Dec (hold steady):** Mon Upper: same 4 station bar rotation, 4 cable moves in 2 pairs (lat pulldown + face pull, seated row + pushdown), new incline press / single arm row / lateral raise / pike push ups, new 12 min EMOM (push press, push up to shoulder tap, high pull, tuck ups, plank jacks, rope). Tue Double Tabata (16 moves, only the rope repeats) + roller duo. Wed Yoga + Pilates with new roller mountain climbers and kneeling roll out. Thu Legs: pistols, dragons, single leg RDL, Cossack; 6 station Booty Rotation now on a rotation timer (Pene 1, Jenna 4); core Tabata with 5 new moves; Wall Sit Showdown. Fri Shed Race: Set It or Beat It (same course). Sat optional walk or rest.
- **Week 29, Mon 21 to Sat 26 Dec (holiday):** Mon Upper Express (2 rounds bars, 4 cable moves, 10 min EMOM). Tue Jingle Bell Tabata + Pilates (new dumbbell snatch). Wed Legs + Booty Express (2 round rotation, 4 min ab blast). Thu Christmas Eve: 12 Days of Christmas for time. Sat Boxing Day walk, yoga or run (optional).
- **Week 30, Mon 28 Dec to Sat 2 Jan (holiday):** Mon Upper Express (bars + Goal attempt, dumbbell station, 8 min AMRAP). Tue Tabata Double Shot + Pilates. Wed Legs + Glutes Express with a pistol test and dead hang showdown. Thu New Year's Eve: Countdown to Midnight (10 down to 1, laps either end). Sat New Year yoga + walk (optional).
- **timer-voice.json / coach-voice.json** — 91 new timer lines and 10 new Tabata moves recorded (0 missing across the app). **sw.js** — pj-fitness-v54.

## Batch 69 (7 Dec): coach names, more variety
- **tools/make_voice_variants.py** — names rebalanced: mostly Penny (for Pene) and Jenna, with Pen, Penelope, Jen and Jay Dog now and then. New takes for the "Pene, X. Jenna, Y. Go!" lines in the pairs and rotation timers.
- **timer-voice.json / coach-voice.json** — every named take re-recorded for Week 27 timers, cues and Week 27 Tabata moves (old Jay Dog heavy takes removed from all weeks). **sw.js** — pj-fitness-v53.

## Batch 68 (7 Dec): Week 27 Monday, 4 station bar rotation
- **data.js** — Beast Pairs split into **Beast Bars: 4 Station Rotation** (Dip Hold, Dead Hang, Tricep Dips, Negative Pull Ups; 3 rounds, 40 sec work, 20 sec rotate, 45 sec round rest; Pene starts Station 1, Jenna Station 2) and **Beast Cables: Pulldown + Face Pull** (pairs, 3 rounds, 40/20, 30 sec round rest). Each bar card has Base, Level up and a Goal number.
- **tracker.html** — new `rotation` timer type (both work at once, Jenna one station ahead).
- **timer-voice.json** — 11 new lines plus Week 27 takes. **sw.js** — pj-fitness-v52.

## Batch 67 (6 Dec): Week 27 Monday, Beast Pairs
- **data.js** — Week 27 Monday reworked so all the Beast work happens in one section and it's free for Matt afterwards. New **Beast Pairs: Bars + Cables** (3 rounds, 45 sec turns, 15 sec swap): Pair 1 is Dip Bar Triceps (hold + negative dips) alongside Negative Pull Ups and Dead Hang, Pair 2 is Lat Pulldown alongside Rope Face Pull. Both work at the same time, then swap stations. Removed: Skills Lab, Lat Tower (straight arm pulldown and scapular pull ups dropped), Bench Arms (preacher curl and bench dips). EZ Bar Bicep Curl added to Station 2. Cooldown lat stretch moved off the Smith bar to a doorframe.
- **tracker.html** — new `pairs` timer type: together, Pene does move A while Jenna does move B, then swap; solo, it's A then B.
- **timer-voice.json** — 11 new coach lines plus Week 27 takes. **sw.js** — pj-fitness-v51.

## Batch 63 (2 Dec)
- Fix: Weeks 26 and 27 Tabata blocks (6) and EMOM blocks (2) were missing their `timer` field, so no Tabata or EMOM button showed. Added. EMOM voice lines generated. Cache pj-fitness-v46. Checked every day in Weeks 26 and 27 shows the right timer buttons.

## Batch 62 (1 Dec)
- Pene: Shed Race #1 never happened in Week 25, so Week 27 Friday is now "Shed Race #1: Set Your Time" (same course, sets the benchmark). Cache pj-fitness-v45.

## Batch 61: Weeks 26 and 27 (29 Nov)
Pene: Monday 30 Nov off (Jenna driving back from QLD, two late nights). Week 25 had one or two missed sessions, so Week 26 holds steady and Week 27 steps up only if Week 26 is finished. Jenna is back on Thursdays both weeks. Shed Race #2 on Friday of Week 27.
- **Week 26, Tue 1 to Sat 5 Dec (hold steady):** Tue Upper Strength + EMOM (negatives + new pike push ups, lat pulldown + face pulls, new bench press and seated press partner station, bench arms with new buddy moves, 5 new EMOM moves). Wed Double Tabata (Cardio + Rope, light on legs; Core + Upper) + Pilates Roller Duo with the new roller dead bug. Thu Legs + Pistols + Abs (4 move Skills Lab with single leg RDL, 6 station Booty Rotation with leg curls and Smith squats, core Tabata, Wall Sit Showdown). Fri Yoga (NTC) + Pilates Sculpt. Sat Intervals (30/30 x 10) + Handstand Skills (wall walks) + bench arms (incline press, incline curl). Saturday counts this week.
- **Week 27, Mon 7 to Sat 12 Dec (step up if earned):** Mon Upper Strength with harder negatives, straight arm pulldowns back, standing press, preacher curl plates, 12 minute EMOM (6 moves). Tue Double Tabata (16 moves, only the rope repeats) + Pilates. Wed Yoga + Pilates. Thu Legs: pistols 2 full as Base, skater squats, new rotation (leg extension, hip thrust, Olympic bar RDL, Smith reverse lunge, goblet squat, frog jumps; bench and bar stations side by side so no clashes), new core Tabata, Dead Hang Challenge. Fri Shed Race #2 (same course). Sat optional run or walk.
- No bands, no unweighted split squats, no 2 move stations. timer-voice.json regenerated (all lines voiced, incl. the Batch 59 and 60 lines). coach-voice.json: Tabata clips added for 11 moves that were missing them. Offline cache pj-fitness-v44.

## Batch 60: Week 25 Thursday rebuilt for Pene + Ax (25 Nov)
Pene is training with Ax (11) on Thursday and doesn't like stations with only 2 exercises. She can do 1 to 2 full pistols and can almost do a dragon squat.
- Title Legs + Pistols + Abs (with Ax), 50 min. Warm up: Skipping Rope (two ropes), Leg Swings, Walking Lunge with Twist, Cossack Shifts, Ankle Rocks, Deep Squat Hold.
- Skills Lab: Pistols + Dragons, 4 moves side by side, 2 rounds (Pistol Squat full then assisted on the frame, Dragon Squat assisted, Single Leg Balance Reach, Cossack Squat).
- Booty Rotation: 6 stations, 45/15 x 3, 90 sec between rounds (Bench Hip Thrust, Goblet Squat, Bulgarian Split Squat on the step, Olympic Bar RDL, Cable Pull Through, Skater Jumps). Pene starts 1, Ax starts 4.
- Core Tabata: 8 moves, 16 intervals. Dead Hang Challenge to finish.
- Ax version is the last variant on every card: bodyweight, cables lightest pin, no Smith, Olympic bar Pene only. Offline cache pj-fitness-v43. New lines use the phone voice.

## Batch 59: Week 25 Monday, Station 3 Bench Arms (23 Nov)
The adjustable bench arrived with leg curl/extension and a preacher curl pad. New partner block before the EMOM (40/20, 2 rounds): EZ Bar Preacher Curl (bar alone; Jenna can use one 5 kg DB) with Hammer Curls buddy, Bench Tricep Dips (knees bent base, legs straight level up) with Plank Shoulder Taps buddy. Monday now 50 min. New lines use the phone voice until timer-voice.json is regenerated. Offline cache pj-fitness-v42.

## Batch 58: Week 25 Thursday, Pistol Squat Skills Lab + control buddy moves (17 Nov)
Pene wants movements with strength and control (pistol squats), plus single leg balance, side to side strength, core control and flow moves, with lots of variety.
- Title Legs + Pistol Skills, 50 to 55 min. Warm up adds Ankle Rocks and Deep Squat Hold (pistol depth prep).
- New opener: Skills Lab: Pistol Squat, 2 rounds, 30 sec turns, 20 sec swap. Assisted Pistol Squat (Smith bar) ↔ Cossack Squat; Box Pistol to Chair ↔ Slow Bear Crawl. Progress over coming weeks: less help, lower chair, then full pistol.
- Buddy moves: Goblet Squat ↔ Hollow Hold, Farmer Carry ↔ Side Plank, RDL ↔ Single Leg Balance Reach, Reverse Lunges ↔ Hollow to Arch Roll.
- timer-voice.json regenerated, all lines voiced. Offline cache pj-fitness-v41.

## Batch 57: Week 24 Tuesday warm up variety (17 Nov)
- Arm Circles (done Monday) → Hip Circles, 8 each direction. Offline cache pj-fitness-v40.

## Batch 56: Week 24 Tuesday warm up (17 Nov)
- Cat Cow Stretch (done Monday) → World's Greatest Stretch, 4 each side. Offline cache pj-fitness-v39.

## Batch 55: Week 24 Thursday, kickbacks get their own station (17 Nov)
Pene: 20 sec per leg inside a 40 sec turn can't fit strapping the ankle on, crawling back to the stack and 10 reps. The exercise is fine, the structure wasn't.
- Station 2 is now Romanian Deadlift only (40 sec turns, plank hold buddy, 45 sec between rounds).
- New Station 3: Cable Kickback, 2 rounds, 90 sec turns (both legs, strap swap halfway), 30 sec swap to hand the strap over, dumbbell glute bridge buddy.
- estTime 50 to 55 min. timer-voice.json regenerated, all lines voiced. Offline cache pj-fitness-v38.

## Batch 54: Week 24 Thursday rebuilt, Glutes, Legs + Abs (17 Nov)
Pene: likes Smith squat and reverse lunges but wants a move in between so the partner isn't waiting on the Smith; doesn't like the banded section (only one small fabric band, big loop bands awkward); wants more abs alongside the summer legs and glutes focus.
- Title Glutes, Legs + Abs, 45 to 50 min. No bands anywhere: warm up crab steps → bodyweight lateral lunge.
- Station 1 buddy moves: squat ↔ dumbbell sumo squat, reverse lunge ↔ dead bug. Station 2: RDL buddy plank hold (kickback keeps dumbbell glute bridge).
- AMRAP: push ups → reverse crunch (10 reps).
- Band Booty Burner → Summer Abs + Booty Finisher: frog pumps, single leg glute bridge, side plank hip dips, dead bug, bicycle crunch, 40/20 x 2.
- timer-voice.json regenerated (all Thursday lines voiced, together and solo). Offline cache pj-fitness-v37.

## Batch 53: Week 24 Tuesday Tabata B arm swaps (17 Nov)
Pene: the stepping block is only a 20 cm aerobic step, too low for tricep dips, and she's sore from Monday's arms.
- Tabata B: **Close Grip Push Ups → Glute Bridge** (Level up: single leg) and **Tricep Dips → Superman Hold** (Level up: lift and lower). Format note updated.
- Coach voice: Superman Hold clips recorded (ready, go, halfway, last, next) in the Tabata voice; Glute Bridge already had them.
- Offline cache pj-fitness-v36.

## Batch 52: New home dashboard (16 Nov)
Pene: the home page still talked about Weeks 11 and 12 and needed something fun.
- **index.html** is now a live dashboard that works itself out from data.js and the synced history, so it never goes stale: current week and dates (from each week's dates line), Up next session with a Let's go button, this week's progress ring and day chips (optional days don't count), sessions finished, hours trained, week streak, weeks in the program, each person's biggest fitness test win (logged retests included), last session card, a daily science bite, and quick links (Progress added).
- Offline cache pj-fitness-v35.

## Batch 51: Round Timer and EMOM now talk over Spotify (16 Nov)
Pene: on Monday upper body, starting the Round Timer or the EMOM stopped Spotify and there were no voice instructions. Tabata was fine.
- **Why**: Tabata talks with recorded clips played as sound effects, which can mix over Spotify. The Round, EMOM, AMRAP, Partner and Race timers used the phone's built in speech voice, and on iPhone that voice always pauses other apps. The phone audio rule was also left on Tabata's setting, which doesn't mix.
- **Fix**: every line those timers say (275 lines, every week, solo and together) is now recorded in the same coach voice as Tabata, in **timer-voice.json** (6 MB, loaded only when a timer opens). While a timer is open the phone is told to mix with other apps, then it's put back on close. The phone voice is only a fallback for a line with no clip.
- **tabata.js is untouched.**
- **New weeks**: when a batch adds timer blocks, rerun tools/list_timer_lines.py then tools/make_timer_voice.py (keeps existing clips, records only new lines).
- Offline cache pj-fitness-v34 (timer-voice.json added).

**Testing**: Playwright, Week 25 Monday: EMOM, Station 2 Round Timer and Lat Tower Partner timer each played recorded clips with zero phone voice calls, mix rule on while open and restored on close. Tabata Tuesday still runs on its own rule with its clips. No page errors. Spotify behaviour still to confirm on the iPhone.

## Batch 39: Thursday with Ax, runs and walks tracker, week download (4 Nov)
Pene is training with her son Ax (11) again. Tuesday they ran 2.3 km in under 20 min together.
- **Week 22 Thu is now "Run + Strength Squad"** (about 50 to 55 min, log as Pene solo, Ax follows along): the 2.3 km loop with an optional lamp post sprint game, then **Block 1: Push + Pull Power** (3 x 8: proper push ups to form fail then knees, lat pulldown, pike push ups, chin ups for Ax or cable row for Pene), **Block 2: Fun Strength Circuit** (40/20 x 2: burpees, reverse lunges, bear crawl, squat jumps, shoulder taps, mountain climbers) and **Hang Time** (dead hang, dip support, hollow hold). Ax versions on every card: bodyweight, bar and lightest cable pin only, no Smith machine.
- **Run and walk log**: finishing any day with a run, walk or jog in a block now asks for distance, time and who you went with (quick chips: Solo, Ax, Jenna, plus any name you type). It can't be archived without distance and time. Saved as `cardio` on the archive entry.
- **Progress page: Runs & walks card**: total km, runs vs walks, best pace, longest outing, pace chart (higher is faster), who you move with, latest 8. Plus "Log a run or walk" for outings outside a planned day. Runs are also in the full Claude export.
- **Progress page: Download a whole week**: pick a week, download a styled report page (tiles, every session, every exercise per person, runs, feel, notes, printable) or copy it as text for Claude.
- Offline cache pj-fitness-v22.

## Batch 38c: Skills Lab for rings and handstands (1 Nov)
Pene's bigger goal: gym rings, handstands and circus style tricks, built on a strong core and moving her body well. The dip attachment has arrived. Week 22 gets a short **Skills Lab** (2 rounds, 20 sec holds, 40 sec rest) on two days:
- **Mon (first, while fresh):** Dip Support Hold (new dip attachment), Scapular Pull Ups, Dead Hang. Monday now about 50 min.
- **Fri (after the Tabata):** Elevated Pike Hold (feet on the block, handstand shoulder prep), Hollow Hold, Dip Support Hold. Friday about 42 min.
New library entries SK001 and SK002. Same cache (v21).

## Batch 38b: lighter shoulder press (1 Nov)
Pene bailed on the standing Smith press: the Smith bar is 20 kg before plates. Week 22 Monday swaps it for a **Standing Dumbbell Shoulder Press on 5 kg dumbbells** (3 x 8 to 10), and Friday's arm block becomes **Arms + Shoulders** with a second round of the same press (2 x 10), so shoulders get two practice days. New library entry S007. Same cache (v21), Week 22 only.

## Batch 38: Week 22, Pene solo week (1 Nov)
Pene is training alone all week, so every day is built solo (switch to Pene solo first). About 45 min a day, loads held at Week 21's pins and bars (Week 21 completion not yet checked), with fresh moves for variety. No partner or walk tab this week.
- **Mon: Upper Body + Core.** Week 21's Beast stations at the same pins (seated row now on last week's pin), rope arms, then a NEW Core Trio: kneeling ab wheel rollout, dead bug, side plank.
- **Tue: Run + Core.** Easy 25 to 30 min run, then Option A Pilates Core (plank pike, hip swivel, NEW bird dog, side plank hip lifts, hollow hold) or Option B Light Arms.
- **Wed: Yoga (NTC) + Pilates Sculpt.** Foam roller bridge replaces reverse plank leg lifts.
- **Thu: Lower Body (Steady).** 2 rounds: Smith squat, 7 kg DB RDL, NEW step ups on the block, NEW foam roller bridge, rope pull through, then a foam roll with hamstrings added.
- **Fri: Tabata + Arms.** 8 no leg moves (Bear Crawl new in), all with coach clips, then Light Arms.
- **Sat: Run or Walk (optional).** Tick one, skip the other.
- Week 21 parked as closed once (`pj-week21-closed-v1`). Offline cache pj-fitness-v21.

**Testing**: Playwright: opens on Week 22 in together and Pene solo, all 6 days render with their timers (round, partner and Tabata), a stale saved Week 22 record rebuilds with no blank day, other pages load, no errors.

## Batch 37: Week 21, Pene solo week (27 Oct)
Jenna is on gentle walks only this week, so Week 21 is built for **Pene solo** (switch to Pene solo on the tracker first). About 45 min a day, loads held at Week 20's pins and bars, and leg volume kept low after last week's soreness.
- **Tue: Run + Core.** Easy run, 25 to 30 min at a chatty pace, then a choice: Option A Pilates Core Finisher (plank pike, hip swivel, dead bug, side planks, bicycle crunch, 40/20 timer) or Option B Light Arms (EZ bar alone curl, rope pushdown, 3 kg lateral raise). Skip the block you don't do.
- **Wed: Upper Body + Core.** Lat pulldown, NEW seated cable row (lat seat foot plate, learning round), standing Smith press, half kneeling landmine press (3 rounds of 10, rep based with a tap to start each rest), then one rope on one side pulley: face pull, pushdown, hammer curl, then a quick core finisher.
- **Thu: Lower Body (Light).** 2 rounds only: Smith squat, 7 kg dumbbell RDL, split squat with a hand on the frame (bodyweight), glute bridge, rope pull through, then a foam roller leg release.
- **Fri: Yoga (NTC) + Pilates Sculpt.**
- **Sat: Tabata or Walk (optional).** 8 core and upper moves, zero leg work (all have coach voice clips).
- **Any day: Walk with Jenna.** The pivot tab: an easy flat walk together, plus optional bonus core for Pene.
- Week 20 is parked as closed once so the tracker opens on Week 21 (Reopen week brings it back). Offline cache pj-fitness-v20.

**Testing**: Playwright: opens on Week 21 in Pene solo and together mode, all 6 day tabs and every exercise render, every timed block builds its guided steps, stale saved progress (sitting on Week 20, an old shaped Week 21 record) still lands on Week 21 with no blank day, other pages load, no errors.

## Batch 36: sore legs Friday (22 Oct)
Pene: legs still stiff and sore from Tuesday's Smith squats and reverse lunges. Week 20 Friday is now **Recovery Core + Foam Roll** (30 min), replacing Batch 35's Rainy Day Tabata. It has a gentle warm up, one Tabata with zero leg work (Push Ups, Plank Shoulder Taps, Bicycle Crunch, Russian Twist, Mountain Climbers, Sit Ups, Plank Jacks, Flutter Kicks; all have coach clips), a Foam Roller Leg Release (quads, glutes, hamstrings, calves, adductors; untimed, take turns) and a long stretch. Walk instead if the rain clears. Offline cache pj-fitness-v19. Includes Batch 35, so upload this one even if 35 never went up.

**Testing**: Playwright: Friday renders together and Pene solo, an old saved Friday record rebuilds cleanly, the Tabata player opens on Push Ups, Week 20 regression all pass, no errors.

## Batch 35: rainy Friday (22 Oct)
Rain forecast for Friday, so the Week 20 walk is now **Rainy Day Tabata + Stretch** (30 min): warm up, Tabata 1 Cardio Kick Off (Star Jumps, Reverse Lunges, Mountain Climbers, High Knees, Plank Jacks, Skater Jumps, Push Ups, Squat Jumps), Tabata 2 Core Burner (Bicycle Crunch, Plank Shoulder Taps, Glute Bridge, Flutter Kicks, Russian Twist, Sit Ups, Bear Crawl, Mountain Climbers), long stretch with box breathing. All 16 moves already have coach voice clips. If the rain clears, walk and tick the day done. Offline cache pj-fitness-v18.

**Testing**: Playwright: Friday renders together and Pene solo, an old saved walk record rebuilds cleanly, the Tabata player opens on Star Jumps, Week 20 regression all pass, no errors.

## Batch 34: leg press swap + clearer partner moves (19 Oct)
- **Leg press attachment is delayed**, so Week 20 Tuesday's leg press station is now **Station 3: Rope Pull Through** (side pulley at the very bottom, rope, lightest pin). Waiting partner does glute bridges.
- **"Partner meanwhile" was confusing.** The line under each move now says what it means: "⇄ While you wait your turn: Glute bridge hold" with a 🔍 how-to search, plus "Bonus move to keep warm, nothing to log. Solo? Do it after your turn." Coaching jobs read "👀 Waiting partner's job: watch from the side for a flat back".
- Offline cache pj-fitness-v17.

**Testing**: Playwright: all Week 20 days render, Pene solo, stale saved progress, other pages, no errors.

## Batch 33: Week 20 (19 Oct)
Tue to Thu plus an optional Friday, about 45 min each, loads held steady (Week 19 mostly done, felt right).
- **Tue: Lower Body + Glutes.** Smith squat and reverse lunge (empty bar), landmine squat and Olympic bar RDL (empty bars), NEW Beast station: leg press (lightest pin, learning round), Pilates Glute Finisher (foam roller bridge, plank pike).
- **Wed: Upper Body + Pilates Core.** Week 19's stations at the same notches and pins (Smith 2 rounds, rope station without the hammer curl to fit 45 min), NEW Beast station: lat pulldown, then the Pilates Core Finisher.
- **Thu: Yoga (NTC) + Pilates Sculpt.** Nike Training Club yoga class on the TV as the warm up tick, then the foam roller Pilates Sculpt block.
- **Fri: Walk (optional).** Mark it skipped if it doesn't happen.
- Week 19 is parked as closed once so the tracker opens on Week 20 (Reopen week brings it back). Offline cache pj-fitness-v16.

**Testing**: Playwright: fresh browser opens on Week 20 Tuesday, every exercise on all 4 days renders, Pene solo mode renders, stale saved progress in an old shape still renders fully, other pages load with no errors.

## Batch 32: BLANK DAY BUG FIXED (14 Oct)
Pene: in Pene solo mode, Tuesday showed nothing at all except the solo banner.

**Cause**: each day's saved progress is laid out to match the workout as it was when the day was first opened. Pene's phone saved Tuesday back when it had 3 blocks. Batches 23 and 30 changed Tuesday (new stations, then a 4th Pilates block), so the app went looking for progress for block 4 that didn't exist, crashed ("Cannot read properties of undefined (reading 'roundSkipped')"), and drew nothing after the banner. Fresh test phones never hit it, because they had no old record. This affects ANY day that changes after someone has opened it.

**Fixed**:
- Saved progress now records the workout's shape. If the workout has changed, the record is rebuilt automatically, keeping every warm up, cool down and block whose shape still matches (ticks there survive) and starting changed blocks fresh.
- Safety net: if a day ever fails to draw, you get a "🔧 Reset and load this day" button instead of a blank screen. History and finished workouts are never touched.
- Includes Batch 31's Wednesday tab. Offline cache pj-fitness-v15.

**Testing**: Playwright with a Pene solo saved record in Tuesday's old 3 block shape. Current live code: blank, only the solo banner, with the exact error above. Fixed code: all 6 sections render (warm up, 4 blocks, cool down), the ticks in the unchanged block are kept, and there are no errors.

## Batch 31: a Wednesday tab for today (14 Oct)
Pene couldn't find today's workout: Batch 30 put it under the Tuesday tab (the session she missed), and there was no Wednesday tab. Week 19 now has a **Wednesday** tab, "Upper Body + Pilates (Pene)". It's a copy of Tuesday (pull up bar, Smith machine, rope pulley, Pilates Core Finisher) with a note to switch to Pene solo first. The Tuesday tab stays for Jenna to catch up. Offline cache pj-fitness-v14.

## Batch 30: Pilates foam roller moves, Thursday rebuilt, solo fix (14 Oct)
Pene: Thursday doesn't work for her. She doesn't like Tabatas that only alternate 2 moves (she wants more moves, fewer rounds) or the skipping rope with one person rope-less. She loved the Pilates foam roller pike and hip swivel and wants Pilates blended in. She ran 3 km on Tuesday plus her own core, so missed Tuesday. Jenna is out today (Wednesday), and Pene wants to train solo.

**Today (Wed, Pene solo)**: Tuesday's Upper Body Learn While We Train, in Pene solo mode, now finishing with a new **Pilates Core Finisher**: Foam Roller Plank Pike and Foam Roller Hip Swivel, each with step by step setup and easier/harder versions. Together, one works on the roller while the other does the mat move (Pilates Hundred, single leg stretch). Solo, the timer gives you both.

**Thursday rebuilt: Tabata Blast + Pilates Sculpt**:
- Tabata 1, Full Body Blast: 8 different moves, one per interval (squat jumps, mountain climbers, reverse lunges, plank jacks, high knees, push ups, skater jumps, star jumps).
- Pilates Sculpt, Foam Roller: pike, hip swivel and reverse plank leg lifts, with partner mat moves (hundred, side lying leg lifts, single leg glute bridge). Partner timer, 2 rounds.
- Tabata 2, Core Burner: 8 different core moves (bicycle crunch, plank shoulder taps, flutter kicks, Russian twist, glute bridge, sit ups, bear crawl, mountain climbers).
- The skipping rope, kettlebell, cable woodchop, ab roller and hanging knee raises are gone from Thursday. The coach voice already has lines for all 15 Tabata moves.

**Solo mode fix**: training solo, a partner "buddy" entry that's a coaching job (watch, spot, time it, check, read the cue...) now becomes a rest instead of a fake 40 sec "Buddy move: watch for sagging hips". Real mat moves stay as buddy moves.

Offline cache pj-fitness-v13. Exercise Library PL013 to PL015.

**Testing**: Playwright: Pene solo Tuesday shows 4 partner timer blocks; the Pilates finisher runs pike, Hundred, hip swivel, scissors; coaching jobs are rests. Thursday's Tabata 1 called all 8 moves in order with 49 of 49 coach lines ready and no built-in voice. No page errors.

## Batch 29: Tabata silent in My music mode, fixed, plus a Sound check (13 Oct)
Pene: with Spotify playing in My music mode, the Tabata was completely silent: no coach and no beeps. The silent switch was off.

**Likely cause**: switching to My music closed the app's sound engine and rebuilt it, so the new phone audio setting would apply. On iPhone a rebuilt engine can stay muted. Any coach lines still being prepared at that moment also failed, and were then wrongly remembered as "missing" for good.

**Fixed**:
- The sound engine is never closed now. The phone audio setting is applied when the page loads (before any sound), and a mode change does a quick pause and resume of the engine instead.
- Every tap on Start also "unlocks" iPhone audio (resumes the engine and plays a silent blip inside the tap).
- The first Start waits up to 2.5 sec ("Loading coach…") for the coach lines to be ready.
- A coach line that fails to prepare is retried, not written off. If the engine still isn't running, lines play through a plain audio element as a backup.
- **New 🔊 Sound check button** on the Tabata screen. It plays a beep and then "Go! Go! Go!", and shows: Engine state · Coach lines ready (for example 19 of 19) · Mode · Phone audio setting. If anything is still silent, those words say why.
- Offline cache pj-fitness-v12.

**Testing**: Playwright. Picking My music while the clips were still loading: the sound check showed the engine running with 19 of 19 coach lines, and played the beep and clip. One tap on Start ran get ready, then work, with the ready clip and no built-in voice calls. The same in Beat. No page errors. The real iPhone and Spotify behaviour still needs confirming on the phone.

## Batch 28: real coach voice, and it talks over Spotify (13 Oct)
Pene: Spotify stopped whenever the timer's voice spoke, and the voice was too fast, short and computer-like.

**Why**: the app used the phone's built-in speech voice. On iPhone, that always pauses other apps' audio, and no setting changes it. Batch 4 had also set it fast and high pitched.

**Fixed**:
- **Recorded coach voice**: 144 clips in Pene's chosen voice ("Coach 2: Heart with extra edge", made with the open Kokoro neural voice: 65% af_heart blended with 35% af_bella, speed 1.12, compressed for punch). Every Tabata line is covered for the 4 current Tabata moves plus 23 common ones (Burpees, Jumping Jacks, High Knees and so on): "Get ready! First up...", "<move>! Go! Go! Go!", "Halfway there!", "Last one! Everything you've got!", "And rest. Next up...", three-two-one, three "Ten more" variations, and "Tabata complete! You absolutely smashed it!".
- All clips are in ONE file, **coach-voice.json** (2.2 MB, base64 MP3s), so it uploads like any other file. Only the clips a Tabata needs are decoded when it opens.
- Clips play through Web Audio as sound effects. **My music** mode sets the phone to mix with other apps and NEVER uses the built-in voice, so Spotify keeps playing underneath. In Beat and Off modes, a move with no clip yet falls back to the built-in voice at calmer settings.
- The built-in voice settings everywhere else (partner and round timers) are toned down to near-natural speed and pitch.
- Offline cache pj-fitness-v11. 22 files in total now (coach-voice.json is new).

**Testing**: Playwright, choosing the mode with the on-screen buttons. My music: the right clips play in order (get ready, 3, 2, 1, go, ten more), with no beat and zero built-in voice calls. Beat: the same clips plus the beat. A move with no clip falls back to the built-in voice in Beat mode. Tabata 2 loads from the bundled file. No page errors. Whether Spotify keeps playing can only be confirmed on a real iPhone.

## Batch 27: Tabata gets music, a big countdown and announcements (13 Oct)
Pene: "the tabata needs some music and a count down timer and announcing the exercises", like the Tabata timers on socials.

**New full screen Tabata player** (tabata.js, opened by every Tabata block's new pink "🔥 Start Tabata ... with music" button):
- 10 second GET READY with "Get ready! First up, ..." and a spoken 3, 2, 1.
- Big ring countdown with huge seconds. Screen colour changes by phase: orange get ready, pulsing pink and purple WORK, deep blue REST, gold DONE with confetti.
- Voice announces every exercise ("Mountain Climbers! Go!"), "Ten more!" halfway, "Rest. Next up, ...", spoken 3, 2, 1 into each work interval, "Halfway there!", "Last one! Give it everything!", and "Tabata complete!". Beeps on the last 3 seconds of every phase.
- 8 interval dots, "Interval 3 of 8 · 2:40 left", the next exercise always shown.
- **Music**: three modes, remembered per phone. **Beat**: a 128 BPM workout beat made live in the app (kick, clap, hats, bass, synth stabs). Full on during work, filtered down during rest, building during get ready, and ducking under the voice. No music files, no copyright. Plays even with the iPhone silent switch on (Safari 16.4+). **My music**: beeps and voice only, set to mix over Spotify or Apple Music where the phone allows. **Off**: voice and beeps only.
- Pause, resume and restart. Wall clock timing, so locking the phone doesn't drift it. Keeps the screen awake. Finishing ticks the block's round for both of you, like the round timer.
- Offline cache pj-fitness-v10. The new file is tabata.js (21 files in total now).

**Testing**: Playwright with a fast forwarded clock ran a full Thursday Tabata 1. Phases went ready, work, rest through to done. Every announcement fired in order (68 voice lines). Pause held the count. Finishing ticked the round for both people. The close button works. No page errors. The beat can't be heard in a headless browser, but its code ran without errors. Check it by ear on the phone.

## Batch 26: test date fix, restart test moved to 12 Oct (12 Oct)
Pene: the repaired times weren't showing, and the test was dated 11 October although it was done on Monday 12th. The 07:38 upload was the Batch 24 files again (no changes), so Batch 25 never went live. This batch includes everything from Batch 25.

**Date bug**: the Log Test form filled in the date with toISOString(), which is the UK (UTC) date. Before 11am in Newcastle that's still yesterday, so the restart test was saved as 11/10/2026. Now it uses the phone's local date. The Progress export file name had the same issue and is fixed too.
**Moved**: data.js fitnessTests.dateMoves shows the saved 11/10/2026 entry as 12/10/2026 on Tests and Progress. The Batch 25 repair (plank 1:50 / 1:15, wall sit 2:10 / 2:18) then applies. Offline cache pj-fitness-v9.

**Testing**: Playwright set to Sydney time at 7:45am Mon 12 Oct, with an entry saved as 11/10 (plank 1/1, wall sit 2/2): Tests and Progress both show it on 12/10 with 1:50, 1:15, 2:10 and 2:18, and push ups and dead hang intact. The form now defaults to 2026-10-12 where the old code gave 2026-10-11. No page errors.

## Batch 25: restart test plank and wall sit repaired (12 Oct)
Pene: after Batch 22 went live, the 12 Oct Wall Sit still showed 0:02 and the Forearm Plank 0:01 for both. Batch 22 stopped new entries breaking, but couldn't repair results already saved (the old form had already thrown the real time away when it saved). Dead Hang was right.

**Fixed**: data.js fitnessTests.corrections holds the real times Pene gave: Forearm Plank Pene 1:50 (110 sec), Jenna 1:15 (75); Wall Sit Pene 2:10 (130), Jenna 2:18 (138). Tests and Progress apply them to any result from 10 to 14 Oct that's under 10 seconds (the bug's fingerprint), so a time logged properly later always wins. Fun Stats only reads the original spreadsheet data, so it's unaffected. Offline cache pj-fitness-v8.

**Testing**: Playwright with data shaped like the real entry (plank 1 and 1, wall sit 2 and 2, dead hang fine): both pages show 1:50, 1:15, 2:10 and 2:18, with push ups and dead hang untouched. A later proper entry of 1:55 for Pene's plank beats the repair. No page errors.

## Batch 24: new FitGirls app icon (12 Oct)
Pene wanted a more exciting icon for the phone home screen. Picked the P&J monogram combined with a little dumbbell, named FitGirls.

- New icon files: apple-touch-icon.png (180, iPhone), icon-192.png, icon-512.png (Android, also maskable), favicon-32.png, icon.svg (source).
- Every page links the apple touch icon and favicon. The home screen name is now FitGirls (manifest short_name and the iPhone title).
- Offline cache pj-fitness-v7.
- **Existing home screen icons don't update by themselves**: delete the old icon and add the app to the home screen again.

## Batch 23: learn while we train, plus the Beast Guide (12 Oct)
Pene: Monday got through the tests, the Smith machine and some cables, but there wasn't time for a real workout and they still don't feel confident on the machine. Picked "learn while we train".

**Week 19 Tuesday rebuilt: Upper Body, Learn While We Train** (two stations only):
- Station 1a, Pull Up Bar: dead hang, scapular pull ups, negative pull ups, 2 rounds, partner timer.
- Station 1b, Smith Machine: inverted row and incline push ups at ONE bar height (no adjusting mid block), 3 rounds.
- Station 2, Rope on One Side Pulley: rope row, face pull, tricep pushdown, hammer curl. One attachment all session, only the pulley height changes, with a 20 sec change over built into the timer.
**Thursday**: same workout, now with setup notes for the cable woodchop station and steps for hanging knee raises and the ab roller.

**New in the tracker**:
- Machine moves show a station tag on the card ("🔧 Side pulley · chest height · rope").
- How to opens with "Set up the machine" steps first, then the exercise steps. Exercises can carry their own steps, watch out note and easier/harder options, so cable moves no longer borrow dumbbell row advice.

**New page: Beast Guide** (beast.html, in the nav and on Home): the machine's key numbers (2 x 120 kg stacks, side pulleys 2:1, lat 1:1), a numbered map of the parts, "How do I" steps (pulley height, weight pin, the 2:1 thing, Smith hooks, safety stops, lat seat, landmine, loading plates), an attachment checklist with Copy for Claude, a menu of exercises per station, and five safety rules. Offline cache pj-fitness-v6.

**Testing**: Playwright: Tuesday renders 3 partner timer blocks and 9 station tags; the rope block builds 16 timer steps; How to shows 3 setup steps on Rope Cable Row and hides setup on non machine moves; cable variants replace the dumbbell ones; Beast Guide fits a 390 px phone with no sideways scroll and saves attachment ticks; no page errors on any page.

## Batch 22: hold times now record properly, and results can be fixed (12 Oct)
Pene: the restart test recorded Forearm Plank and Wall Sit wrong for both of them, both held over a minute.

**Cause**: the Fitness Tests form used a plain number box labelled "in seconds" and read it with parseInt, so a time typed as minutes (like "1.20") was cut to 1 second.

**Fixed**:
- Hold time boxes (Plank, Wall Sit, Dead Hang) take a time: "1:20", "1.20", "1m 20", "1 20" all mean 1 min 20 sec. A plain number like "80" means seconds. A live preview under the box shows what it read ("= 1 min 20 sec"), and Save refuses anything it can't read.
- **Fixing a result**: log again with the same date and fill in only the boxes being fixed. Those override the earlier values, and everything else on that date stays as it was (it used to wipe the whole date). Same merge on the Progress page.
- Progress page now also reads test results saved on the phone, not only from the cloud.
- Page intro mentions Dead Hang, and Jenna is pink not gold. Offline cache bumped to pj-fitness-v5.

**Testing**: Playwright: 12 time formats parse correctly (bad ones rejected); seeded a 12/10 entry with plank and wall sit at 1 second, re-logged only those two as 1:20, 1.45, 1:10 and 95, and the date shows 80, 105, 70, 95 with push ups and dead hang unchanged on both the Fitness Tests and Progress pages; no page errors.

## Batch 21b: Monday becomes Test + Discover the Trainer (11 Oct)
Pene: not ready to squat with weight on the Smith machine yet, wants to test where they're at and learn the trainer, its attachments and the landmine together with Jenna first.

**Week 19 Monday rebuilt** (Tuesday and Thursday unchanged):
- Restart Fitness Test first, while fresh (same 5 tests).
- **Discover 1: Smith Machine**: safety walkthrough (hook and unhook, set the safety stops), bodyweight squat to the stops (no bar), then find your bar height for inverted rows and incline push ups.
- **Discover 2: Cables and Attachments**: lay out the attachments, learn the pop pin and the weight pin, then cable row, face pull, tricep pushdown, half kneeling pulldown, Pallof press and an optional ankle strap kickback. Lightest pin first, go up until 10 reps feel steady with about 4 left in the tank.
- **Discover 3: Landmine and Olympic Bar**: what a landmine is, setup, half kneeling landmine press, optional landmine squat, empty bar RDL practice. No plates.
- Short partner Core Finisher (Dead Bug, Side Plank) on the partner timer.
- Discovery blocks have no timer on purpose. The weight boxes are for logging the setting that felt right (pin, notch), which sets Week 20's starting loads.
- 6 more Exercise Library entries.
- Trainer confirmed as the Arrow Beast Ultimate Multi Gym (dual 120 kg stacks, side pulleys 2:1, lat pulldown 1:1, J-cups, spotter arms, landmine, dip bar, lat seat with row foot plate, leg press attachment). Cable note now explains the 2:1 ratio, and the pulldown uses the seat.

**Testing**: Playwright: Monday renders all 7 sections, the Core Finisher partner timer ticks both people, no unexpected page errors.

## Batch 21: Restart week, new partner and Tabata workouts (11 Oct)
Pene: two weeks off, restarting this week with the new functional trainer (Smith machine, cables, pull up bar, Olympic bar and plates, no bench yet). Wanted core and calisthenics style strength, Tabata, partner formats where one works while the other spots, and a restart fitness test, all in the app.

**New block styles in the tracker**
- **Tabata timer**: 8 intervals of 20 sec on and 10 sec off, alternating the block's moves, with "Interval 3 of 8" on screen. The whole Tabata counts as one round.
- **Partner timer (I Go, You Go / Hold and Work)**: each exercise gives Pene a timed turn, a short swap, then Jenna's turn. The screen and voice say whose turn it is and what the other person does (spot and coach, or the "buddy move" printed on the card). In solo mode it becomes your turn, then the buddy move or a rest.
- Blocks can show a short coloured "how this block works" note, and cards show "Partner meanwhile: ..." when there is a buddy move.

**Week 19 (Mon 12, Tue 13, Thu 15 Oct), re-entry week**
- **Monday, Restart Test + Lower Body**: the four usual fitness tests plus a new Dead Hang test, then Smith Squat, Olympic Bar RDL and Cable Pull Through as I Go, You Go, then a bodyweight core circuit.
- **Tuesday, Upper Body Calisthenics**: Pull Up Journey (dead hang, scapular pulls, negatives, hanging knee raises), machine strength I Go, You Go (Smith inverted row, cable pulldown, standing Smith press, Pallof press), the Push Up Block back as Smith bar incline push ups, and an Arms Tabata.
- **Thursday, Tabata Conditioning + Core**: two Tabatas (the skipping rope's debut), a Hold and Work power finisher, and the ab roller's first outing.
- Machine and bar weights say "start light, type in what you used" until the plate list is confirmed.

**Also**: Fitness Tests now has a 5th test (Dead Hang Max Hold) and the next test date is 12/10/2026. Weeks 13 to 18 are parked as closed once so the tracker opens on Week 19 (Reopen week brings any back, nothing deleted). 17 new Exercise Library entries (FT001 to FT017). Offline cache bumped to pj-fitness-v4.

**Testing**: headless browser (Playwright) on the cloned repo: tracker opens on Week 19 Monday with Mon/Tue/Thu tabs; partner timer builds the right turn by turn sequence and ticks round 1 for both people when finished; Tabata builds 8 intervals; solo mode swaps in buddy moves; Fitness Tests shows 5 charts and 5 entry rows; zero unexpected errors across all pages.

## Batch 20: train apart, record separately (26 Sep)
Pene: "I want us to be able to record separately." Needed for Week 18, with Pene in hotels and Jenna at home.

**Built**: a "Training:" switch under the day tabs on the Tracker, with three options, remembered per phone.
- **Together**: exactly how it has always worked, one shared session, both of you on screen.
- **Pene solo / Jenna solo**: that phone shows only your own rows, keeps your own ticks, warm up, cool down and timer, and has its own Finish Workout. Each solo record is saved to its own cloud field (progressJson_pene / progressJson_jenna) so two phones training at the same time never overwrite each other, and the other phone changing days never moves your screen.
- A day finished solo drops off the tabs only for that person. A day finished together still counts for both.
- Solo sessions are archived with who: 'pene' or 'jenna' (together sessions are who: 'both'). Progress counts each person's own sessions (together plus their own solo ones), Fun Stats history tags solo sessions ("Pene solo"), and both export-to-Claude features name them.

**Testing**: headless browser (Playwright): Together shows both people's rows, Pene solo shows only Pene's with a solo banner, a tick in Pene solo saves only to Pene's record (the together record stays untouched), Jenna solo shows none of Pene's ticks, finishing Monday as Pene solo archives who: 'pene' with only Pene's numbers and moves Pene on to Tuesday while Jenna and Together both stay on Monday, Fun Stats and Progress load with the new entry, zero page errors.

## Batch 19: Week 18 travel week, all bodyweight Pilates, yoga and running (26 Sep)
Pene: travelling for work in hotels that may or may not have a gym, Jenna at home with no gym. Wanted Pilates core (reverse plank leg lifts, plank hip twists, foam roller plank pike, plank to downward dog), yoga that runs on the phone, and a jog or run. No weights. Goal: lean, toned summer bodies.

**Week 18 (Mon 28, Tue 29 Sep, Thu 1 Oct)**, every block runs on the guided round timer:
- **Monday, Pilates Sculpt: Glutes & Core**: Pilates Lower Burn (squat pulses, reverse lunge to knee drive, single leg glute bridge left and right, side lying leg lifts left and right) plus Pilates Flat Tummy Core (reverse plank leg lifts, plank hip twists, plank pike with foam roller or towel slide, plank to downward dog, Pilates hundred). Quiet, no jumping, hotel friendly.
- **Tuesday, Bodyweight Upper + Yoga Flow**: push ups (full to knees), chair or bed edge tricep dips, superman Y-T-W, pike push ups, plank up downs, bear plank shoulder taps, then a 2 round timed yoga flow (downward dog, low lunge both sides, warrior 2 both sides, chair, boat, cobra).
- **Thursday, Run Intervals + Pilates Core**: 6 rounds of 1 min run plus 1 min recovery walk, then a Pilates core finisher (criss cross, toe taps, side plank hip lifts both sides, swimming, reverse plank leg lifts).
- Left and right sides are separate cards so the timer gives each side its own turn (same lesson as Batch 18).
- 25 new Exercise Library entries (PL001 to PL012, BW001 to BW006, YG001 to YG005, RN001, RN002).

**Testing**: headless browser (Playwright) against the real cloned repo: Week 18 tab renders with Monday, Tuesday, Thursday; all six round timer buttons render with the right exercise counts and timings; zero page errors (only the known optional audio file 404s).

## Batch 18 — Week 17 Tuesday: Single Arm Row timer fixed, EZ bar clash removed, two big circuits instead of four (22 Sep)
Pene, on the actual workout day: "There needs to be separation in the arm finisher, we can't both use the ez bar. Also the first section... no even split for us to rotate the exercises with the limited equipment... over the arm band pull... High knees and star jumps are fine but it feels like rather than one or two circuits we have multiple mini circuits." Followed up: the "no even split" complaint was actually about Single Arm Row — "the timer won't work if there are two exercises planned for that, as in left arm then right arm."

**The Single Arm Row bug**: Batch 12 merged the Left/Right cards into one "(Alternating)" card to reduce clutter. That's exactly what broke the guided timer — the app gives each exercise card ONE timed work step per round (45 sec, in this block), so an alternating card was cramming both arms into a single 45-second window instead of giving each arm its own turn. Split back into two separate cards, **Single Arm Row (Left Arm)** and **Single Arm Row (Right Arm)**, same 9kg dumbbell, same tempo — now each arm gets its own full 45-second round timer step, properly.

**Built**:
- **Strength & Cardio** (merged, was "Strength" + "Cardio Burst"): Dumbbell Shoulder Press, Dumbbell Chest Fly, Dumbbell Pullover, Single Arm Row (Left Arm), Single Arm Row (Right Arm), High Knees, Star Jumps — 3 rounds, 45s/15s, one continuous circuit. Band Face Pulls dropped per Pene's "I'm over the arm band pull."
- **Arm & Ab Finisher** (merged, was "Arm Finisher" + "Ab Finisher"): EZ Bar Bicep Curl, Tricep Kick Backs, Plank Pull Through, Med Ball Slam, Bicycle Crunch — 2 rounds, 15 reps/20s rest between exercises. Skull Crusher swapped out for Tricep Kick Backs (5kg dumbbells, its old Week 11-13 identity) so the EZ bar is only needed for one exercise, not two — you're never both waiting on the single bar at once.
- Four blocks down to two, per Pene's pick of "two bigger circuits" over a single mega-circuit or just trimming the existing four.
- Two new Exercise Library entries: B008 Single Arm Row (Left Arm), B009 Single Arm Row (Right Arm).

**Testing**: headless-browser (Playwright) against the real cloned repo (which turned out to already be at Batch 17, five batches ahead of the project doc's last note at Batch 11 — same "clone first" lesson from earlier in this project, applied again). Confirmed both round timer buttons render correctly ("7 exercises (45s work / 15s rest)" and "5 exercises (20s rest)"), confirmed Band Face Pulls and EZ Bar Skull Crusher are gone from the rendered page, confirmed every other exercise (including both new Single Arm Row cards) renders correctly for both Pene and Jenna, confirmed zero console errors, visually confirmed via screenshot.

**Delivered**: a corrected 14-file zip (supersedes the Batch 17 zip) via the usual manual upload workflow.

## Batch 17 — Week 17 Tuesday Strength: variety swapped in (20 Sep)
Pene: "The Tuesday the upper body first strength circuit is the same and I'm looking for variety." Fair — Week 17's Tuesday Strength block was carrying over the same 5 moves from Week 16, just at eased weights.

**Swapped in Week 17's Tuesday Strength**:
- Dumbbell Floor Press → **Dumbbell Chest Fly** (chest, shoulders) — 5kg pair, deliberately not the same weight as Shoulder Press (7kg), so both bilateral pair exercises don't compete for the same dumbbells mid-circuit (the exact clash from Batch 13).
- Overhead Tricep Extension → **Dumbbell Pullover** (lats, chest, triceps) — a fresh hybrid move, single dumbbell at 9kg, same weight as Single Arm Row but that's fine since both are single-implement (one pair covers two people).
- Shoulder Press, Single Arm Row, Band Face Pulls unchanged.

Day note rewritten in the short format from Batch 16 — one line per new exercise, muscle group only.

**Delivered**: a corrected 14-file zip (supersedes the Batch 16 zip) via the usual manual upload workflow.

## Batch 16 — Week 17 Monday: Goblet Squat and RDL swapped, day notes now short (20 Sep)
Pene: "I want to change out the goblet squat and rdl on the Monday. Let's do some new things." Plus a standing instruction for every future new exercise: the day note should briefly name the muscle group or benefit, not run long the way notes have been.

**Swapped in Week 17's Monday Strength Circuit**:
- Goblet Squat → **Kettlebell Sumo Squat** (glutes, inner thighs, quads) — first time the kettlebell's been used for a squat rather than just swings.
- Romanian Deadlift → **Single Leg RDL** (hamstrings, glutes, balance) — a dumbbell unilateral variant, sidesteps the light bar's maxed-out 18.5kg ceiling entirely.
- Curtsy Lunge and Step Up onto Block unchanged.

**Day notes are now short by default going forward** — one line per new exercise naming the muscle group or benefit, nothing more. Monday's note is now 5 short lines instead of a paragraph. Applying this format to all new exercises from here on, not just this one.

**Delivered**: a corrected 14-file zip (supersedes the Batch 15 zip) via the usual manual upload workflow.

## Batch 15 — real cardio added, core coverage confirmed, Week 16 and Week 17 (15 Sep)
Pene: "Can we make sure we work our core, I would like more aerobic or cardio, get our bodies moving. I'm not sure but I feel like we have just been doing weights?" A fair read of the program as it stood — worth checking properly rather than just reassuring her.

**What was actually true**: Monday already covers this well (Athletic Circuit is bodyweight cardio-style work — Skipping Rope, Broad Jump, Lateral Bound, Mountain Climbers — plus a dedicated Core block). Thursday had a Core Finisher and a cardio finisher, but that finisher was marked **optional**, so it was easy to skip past exactly when time got tight — which, given the recent "ran out of time" pattern, it probably was. Tuesday was the real gap: Strength, Arm Finisher, and a small Ab Finisher at the end, but genuinely zero dedicated cardio beyond the 2-minute warmup jog.

**Fixed, applied to both Week 16 Thursday (still upcoming) and Week 17 (all three days)**:
- **Thursday's cardio finisher is no longer optional.** Renamed "Cardio Finisher," bumped from 5 to 6-8 minutes, and it's now just part of the session rather than a bonus that's easy to drop.
- **Tuesday gets a new "Cardio Burst" block**: 2 rounds of High Knees and Star Jumps, about 4 minutes total, placed right after Strength and before Arm Finisher. Star Jumps is a new Exercise Library entry (CD019); High Knees already existed (CD006).
- **Monday needed nothing added** — its existing Athletic Circuit and Core block already do what Pene's asking for, noted directly in Monday's day note so it's clear that side of the program was already covered, not overlooked.
- Tuesday's estimated time nudged up slightly (50-55 min) to reflect the added block, still well under the pre-trim 60-65 min sessions from before Batch 12.

**Testing**: same Node-level structural validation as recent batches — every week's blocks/exercises still follow the same schema, `data.js` syntax verified, both Week 16 and Week 17's Thursday and Tuesday blocks confirmed to contain the new content. Full in-browser Playwright regression still not run this session, same honest caveat as recent batches.

**Delivered**: a corrected 14-file zip (supersedes the Batch 14 zip) via the usual manual upload workflow.

## Batch 14 — Week 16 Thursday refreshed too, same boredom fix, brought forward (15 Sep)
Pene: "Can we change the Thursday for week 16 too. I'm bored and I don't feel like working out because I'm bored with it." Week 16's Thursday session hasn't happened yet and comes before Week 17 does, so the same freshness fix built for Week 17 Thursday is brought forward onto this one now rather than making her wait a week for it.

**Built** — Week 16 Thursday gets the identical treatment Week 17 Thursday already got:
- Conditioning Circuit trimmed from 8 exercises to 5 (Renegade Row, the extra Goblet Squat and Plank Jacks rest this week, not deleted).
- Core Finisher swaps Mountain Climber Twist for Flutter Kicks.
- New optional "Fun Cardio Finisher" block added: 5 minutes of easy jog or skipping rope, entirely optional.
- **Weights untouched** — this is purely a variety and session-length fix, not a load change; Week 16 was already holding steady at Week 15's numbers per Batch 8, and that stays exactly as it was.

**Testing**: same Node-level structural validation as Batch 12 — every week's blocks/exercises still follow the same schema, `data.js` syntax verified. Full in-browser Playwright regression still not run this session, same honest caveat as Batch 12.

**Delivered**: a corrected 14-file zip (supersedes the Batch 13 zip) via the usual manual upload workflow.

## Batch 13 — Week 17 Tuesday: real dumbbell clash fixed before it happens again (15 Sep)
Pene, straight after completing Week 16 Tuesday in full: "we had to move the overhead tricep extension dumbbell shoulder press and dumbbell floor press back to 7kg because the arm rows used the 9kg. Which felt just right today, we didn't feel very strong but got everything done." Week 16 Tuesday and Monday are both now marked complete for the first time in a while — genuinely good news, worth noting.

**The real issue**: you and Jenna train side by side at the same time, but only one pair exists of most dumbbell weights (5kg is the only weight with two owned pairs). When two exercises in the same session both call for 9kg, only one 9kg pair is actually available between the two of you, so something has to give. Today that was Shoulder Press, Floor Press and Overhead Tricep Extension all easing to 7kg while Single Arm Row kept the 9kg — and it worked, felt right, everything got done.

**Fixed directly in Week 17's Tuesday** (before it gets uploaded and hits the same clash): Dumbbell Shoulder Press, Dumbbell Floor Press and Overhead Tricep Extension all set to 7kg to match what you just proved works, Single Arm Row (Alternating) stays at 9kg. Tuesday's day note explains why.

**Worth flagging as a standing thing to watch**: any future week that clusters multiple exercises at the same dumbbell weight in one session risks this same clash, since you only own one pair per weight outside of 5kg. Worth checking for this the same deliberate way progression and variety already get checked.

**Delivered**: a corrected 14-file zip (supersedes the Batch 12 zip) via the usual manual upload workflow.

## Batch 12 — Week 17 built: trimmed, varied, and genuinely new (15 Sep)
Pene: "I'm so bored with our workouts and we aren't completing them properly." The real signal behind this: the app's own export showed the same block of exercises being skipped across three sessions running (Goblet Squat, both Bulgarian Split Squats, Romanian Deadlift, both Glute Bridges, all of Athletic Circuit, all of Core, Russian Twist, Bicycle Crunch), Tuesday sessions running 57-60 min with a note saying "Ran out of time to do core finisher," and loads sitting flat since Week 14. Boredom and incompletion are the same problem here, not two — the sessions are too long and too repetitive, so the tail keeps getting cut.

**Week 17 built (Mon 21, Tue 22, Thu 24 Sep)**, trimmed and refreshed rather than just re-run at bigger numbers:
- **Monday**: Strength Circuit cut from 6 exercises to 4 (Bulgarian Split Squat's Left/Right pair merged into one flowing Curtsy Lunge card, one of the two Glute Bridge sides replaced by Step Up onto Block — first time the stepping block's actually been used). Athletic Circuit cut from 5 exercises to 4, swapping in Skipping Rope, Broad Jump and Lateral Bound for Lateral Lunges, Bear Crawl and Skater Jumps — skipping rope has never featured in the program despite Pene owning one. Core swaps Hollow Hold and both Side Planks for Ab Wheel Rollout (ab roller, also never used until now) and a Band Pallof Press. Rounds trimmed 4→3 and 3→2 across the board.
- **Tuesday**: the two Single Arm Row cards merged into one alternating card (same total reps, one less thing to track). Plank Hold dropped from Arm Finisher (redundant with the Fitness Test). Ab Finisher swaps Russian Twist for Med Ball Slam. EZ Bar Curl/Skull Crusher keep sharing one weight, same reasoning as Batch 11.
- **Thursday**: Conditioning Circuit cut from 8 exercises to 5 (Renegade Row, the second Goblet Squat and Plank Jacks rested this week, not deleted — they'll rotate back). Core Finisher swaps Mountain Climber Twist for Flutter Kicks so it doesn't repeat Monday's new Mountain Climbers. New optional "Fun Cardio Finisher" block at the end — 5 minutes of easy jog or skipping rope, entirely optional — directly off Pene's own note that the short jog she added after Week 15 Monday "felt nice."
- **All weights held at Week 16's numbers, nothing progressed** — same "hold steady until a week's actually completed successfully" principle as Batch 8, now also applied to the brand new exercises (they get a session to find their feet before any load gets added).
- **9 new Exercise Library entries added**: L012 Curtsy Lunge, L013 Step Up onto Block, CD015 Skipping Rope, CD016 Broad Jump, CD017 Lateral Bound, CR010 Ab Wheel Rollout, CR011 Band Pallof Press, B007 Single Arm Row (Alternating), CR012 Med Ball Slam, CR013 Flutter Kicks, CD018 Easy Jog or Skipping Rope Intervals.
- Push Up Block was deliberately **not** brought back into Week 17 — trimming for time and reintroducing a whole block in the same week would work against each other. Worth bringing back once the trimmed structure is finishing comfortably.

**Testing**: the new week loads and parses correctly (Node-level structural check against every week's blocks/exercises, `data.js` syntax verified), and every block/exercise/day object follows the exact same schema every other week already uses successfully. **Not done this round**: the full in-browser Playwright regression that earlier batches ran couldn't complete in this session (the headless browser didn't come up in time) — the data itself is verified sound, but the live rendering in a real browser hasn't been re-confirmed the way Batches 1-11 were. Worth a quick look on your end after uploading, particularly the new "Fun Cardio Finisher" block (it won't show a guided round timer, since it's one continuous 5-minute block rather than a work/rest circuit — that's expected, not a bug).

**Delivered**: a corrected 14-file zip (supersedes the Batch 11 zip) via the usual manual upload workflow.

## Batch 11 — EZ bar exercises share one weight, Core Finisher refreshed (6 Sep)
Pene: "let's vary the core finisher some how. Also having the ez bar and the ez bar skull crusher won't work by having different weights - there is not enough time to take the plates off between an exercise in the same circuit."

**1. EZ Bar Bicep Curl and EZ Bar Skull Crusher now share one weight (Week 15 and Week 16, Tuesday's Arm Finisher)**. Real problem, not a nitpick: both exercises sit in the same circuit with only 20 seconds rest between them, and up to now they were set at different plate loads — no realistic way to add or remove plates from an EZ bar in 20 seconds. Fixed by matching Curl DOWN to Skull Crusher's current bar-alone setup ("EZ bar alone (~13 kg), no added plates yet") rather than loading Skull Crusher up to match Curl — same "hold steady, don't guess a progression" logic as everywhere else in this program. Same bar, same setup, zero plate changes needed, for both exercises, for both Pene and Jenna. Once that feels comfortable across a full session, plates can go on for both together next time — not just one of them. Tuesday's day note explains the change.

**2. Core Finisher refreshed (Week 16 Thursday)**. It had been the exact same 4 exercises — Russian Twist, Hollow Hold, Superman Hold, Mountain Climber Twist — since Week 11, with only the Russian Twist's med ball getting heavier over time. Swapped two out: Russian Twist → **Bicycle Crunch** (dynamic rotation instead of a loaded static one) and Hollow Hold → **Plank Shoulder Taps** (anti-rotation stability) — chosen so this block doesn't just repeat what Monday's Core block already covers (Hollow Hold, Deadbug, Side Planks). Superman Hold and Mountain Climber Twist stay, they're still doing distinct work. Thursday's day note explains the swap and suggests rotating this block's exercises every few weeks going forward so it doesn't go stale again — happy to set up a rotation if that's useful rather than doing it ad hoc.

**Testing**: confirmed via Playwright that both EZ Bar exercises now show the identical weight string for both people in Week 15 and Week 16, ran the full 5-page regression (zero unexpected console errors), and confirmed the Core Finisher's guided timer still renders correctly ("▶ Start Round Timer — 4 exercises (30s work)") with the new exercise names showing on the cards.

**Delivered**: a corrected 14-file zip (supersedes the Batch 10 zip) via the usual manual upload workflow.

## Batch 10 — Monday eased back, and "results" now reflect combined weight (6 Sep)
Pene: "I want to goblet squat at 10kg, no progression yet. Especially tomorrow, we've had a big weekend, poor sleep too much alcohol and not feeling well. Bulgarian split squat keep at 7kg dumbell set, which should then show its 14 kg in our results. I see the exercise tracker as the equipment instruction, but our progress should acurately record the weight we worked out so if an exercise uses a set, it should calculate the combined weight."

Two separate things here — a day-specific ease-back, and a genuine calculation bug in how "progress" gets worked out.

**1. Monday eased back (Week 15 and Week 16)**: rough weekend, poor sleep, alcohol, not feeling well — no shame in that, and no progression either.
- Goblet Squat: down to **10 kg dumbbell** (was 12.5kg in Week 15, 15kg in Week 16).
- Bulgarian Split Squat (both sides): back to a **7 kg dumbbell pair** (was 9kg in Week 15, 10kg in Week 16).
- Monday's day note now explains why, and reminds that the in-app skip/round-chip tools are there live on the day if more needs to come off.

**2. The real bug — "results" were reporting per-dumbbell weight, not combined weight**. The exercise card itself is correctly just an equipment instruction ("7 kg dumbbells" tells you which dumbbells to pick up) and that display text is untouched. But everywhere the app calculates a number from that — the Progress page's charts, Personal Bests, the "★ new best" badges on exercise cards, and both export-to-Claude features — was quietly using only ONE dumbbell's weight for any exercise using a matched pair. So a 7kg pair (14kg of actual load, one in each hand) was being charted and exported as "7kg." Bulgarian Split Squat, Dumbbell Shoulder Press, Dumbbell Floor Press, Renegade Row, and Plank Pull Through were all affected.

**Fixed** in both `progress.html` and `tracker.html` (they each keep their own copy of the parsing function): a plural "X kg dumbbells" with no explicit count is now treated as a matched set and doubled for results (7 kg dumbbells → 14kg tracked); an explicit "2 x 12 kg dumbbells" is now correctly multiplied out (24kg, not 12kg); and a weight string that already states its own combined total in brackets (the EZ bar and light bar composite strings from Batch 7, e.g. "...18.5 kg total") now correctly pulls that stated total instead of the first number it happens to contain (that one was a pre-existing bug too — light bar sets were charting as "1kg"). Singular "X kg dumbbell" (Goblet Squat, Overhead Tricep Extension, Single Arm Row, and the "on hips" Single Leg Glute Bridge variant, all one implement) are correctly left alone, not doubled.

**Testing**: audited every distinct weight string across all 6 weeks against the new logic and confirmed each parses correctly (singular vs. plural dumbbells, explicit "N x M", EZ bar/light bar stated totals, barbells, kettlebells, bands, Med Ball, bodyweight). Ran the full 5-page Playwright regression — zero unexpected console errors. Confirmed Monday's Goblet Squat and Bulgarian Split Squat inputs render the eased-back numbers correctly in both Week 15 and Week 16, for both Pene and Jenna. Confirmed directly in the browser that `parseLoad('7 kg dumbbells')` now returns 14, `parseLoad('10 kg dumbbell')` still returns 10, and the EZ bar / light bar total-stated strings return their correct totals.

## Batch 9 — Arm Finisher never had a timer or explicit reps (6 Sep)
Pene noticed Tuesday's Arm Finisher block has no timer and doesn't tell you how many reps to do. Real bug, not a design choice — it's been like this since Week 11.

**Root cause**: every other timed block's tempo string looks like "40 sec active / 20 sec rest" or, for the old rep-based Push Up Block, "10 reps, 20 sec rest" — both formats the app's tempo parser understands, so it shows a working "▶ Start Round Timer" button. Arm Finisher's tempo has only ever said "15 reps" — no rest value — which the parser doesn't recognize as anything, so the button never appeared for this block, in any week, ever. On top of that, the "15 reps" figure only ever showed as a small label next to the block's name; the individual exercise cards themselves just said "2 rounds" with no rep count at all, easy to miss.

**Fixed, across every week (11 through 16)**:
- Arm Finisher's tempo is now "15 reps, 20 sec rest between exercises" — the same format Push Up Block used successfully, so the guided timer now works properly: "▶ Start Round Timer — 4 exercises (20s rest)", walking through each exercise at your own pace and cueing the 20-second rest between them.
- Every rep-based exercise in the block (Hammer Curls/Tricep Kick Backs in Weeks 11-13, EZ Bar Bicep Curl/Skull Crusher in Weeks 14-16, and Plank Pull Through throughout) now states its own qty as "2 rounds, 15 reps" directly on the card, not just in the small block header. Plank Hold is untouched since it's a timed hold, not reps — "Beat last week's time" already covers it.

**Testing**: confirmed via Playwright that the "Start Round Timer" button now renders for Arm Finisher in both Week 15 and Week 16 with the correct exercise count and rest time, confirmed every affected exercise card now shows its rep count explicitly, and ran the full 5-page regression — zero unexpected console errors.

## Batch 8 — Week 16 holds steady, doesn't progress (6 Sep)
Pene's call right after Batch 7 shipped: "I think week 16 should not progress higher weights, we didn't manage to complete everything in week 14. That's the sort of stuff I want you to be looking at and making adjustments so that our progress is steady not unsuccessful."

This was a real miss worth naming plainly: Week 14 wasn't fully completed, and Week 15 (built on top of it) hadn't even been attempted yet when Week 16 stacked a further round of load increases on top — three weeks of progression queued up with no real-world check that any of them actually landed. That's backwards. **Week 16 has been rebuilt to hold every weight and tempo exactly at Week 15's numbers** — no increases anywhere — so there's one full week to actually execute successfully at the current loads before pushing further. Every exercise across Monday, Tuesday, and Thursday now matches Week 15's Monday/Tuesday/Friday numbers exactly (just Thursday instead of Friday, since there's no travel this time). Day notes explain why: the priority is a completed week at these loads, not another jump.

**Going forward**: progression isn't automatic week-to-week anymore by default — it should reflect whether the previous week was actually completed. When real completion/execution data isn't available (skipped rounds, difficulty ratings, notes), the safer default is to hold rather than assume readiness to progress.

**Testing**: confirmed programmatically that Week 16's Monday/Tuesday exactly match Week 15's Monday/Tuesday, and Week 16's Thursday exactly matches Week 15's Friday, weight-for-weight and tempo-for-tempo. Re-ran the full Playwright regression — zero unexpected console errors across all 5 pages, Week 16 shows exactly Monday/Tuesday/Thursday with no Friday, and every weight input renders the held-steady number correctly in both Pene's and Jenna's boxes.

## Batch 7 — light bar plates confirmed, Week 15 finalized, Week 16 built (6 Sep)
Pene confirmed the two things Week 15 was waiting on: the EZ bar and "light bar" plates are both matched pairs (not singles), and there's no Wed/Thu work travel in the coming week, so Week 16 is a rest-of-Friday normal week.

- **Week 15 finalized**: the light bar (used for Romanian Deadlift and Barbell Deadlift) is confirmed at ~1kg empty with matched-pair plates (2.5/1.25/5kg each side) — loaded with everything available, that's **18.5kg total, the max this bar can currently hold**. Both lifts are now set to that number (previously held at Week 14's 20kg / 18-20kg, which turns out not to have been achievable on this bar). Both day notes updated to drop the "still confirming plate count" language since it's resolved.
- **Week 16 built (Mon 14, Tue 15, Thu 17 Sep)** — back to the normal Mon/Tue/Thu split, no Friday, since the travel that shifted Week 15 to Friday doesn't recur:
  - **Monday**: Goblet Squat to 15kg, Bulgarian Split Squat to a 10kg pair, Single Leg Glute Bridge to a 7kg dumbbell. Romanian Deadlift stays at the light bar's 18.5kg max — progressing via tempo (4 sec lower + 2 sec pause) instead of load, since the bar's maxed out.
  - **Tuesday**: Shoulder Press to a 10kg pair, Floor Press to 12.5kg, Overhead Tricep Extension and both Single Arm Rows to 10kg, Band Face Pulls up a band level to 18.2kg. First real added load on both EZ bar moves now the plates are confirmed pairs — Bicep Curl to a 1.5kg plate each side (~16kg total), and Skull Crusher gets its first plate too (0.5kg each side, ~14kg total). Plank Pull Through to a 9kg pair.
  - **Thursday** (built from Week 15's Friday Conditioning content, back in its normal slot): kept at 3 rounds per Pene's own "felt like enough" feedback, progressing via load instead — Renegade Row to a 9kg pair, Farmer Carry to 2 x 15kg, Goblet Squat to 10kg. Kettlebell Swing stays at the only kettlebell owned (4kg), progressing via continuous reps instead of load. Barbell Deadlift is the same light bar as Monday, so it's at the same 18.5kg max.

**Testing**: re-ran the full Playwright regression — confirmed Week 15's Monday and Friday both show the finalized 18.5kg bar weight in both input boxes; confirmed Week 16 shows exactly Monday/Tuesday/Thursday tabs with no Friday; confirmed every Week 16 exercise renders its correct progressed weight in both Pene's and Jenna's input boxes; confirmed the Progress page's export still builds without errors with Week 16 in the data; confirmed zero unexpected console errors across all 5 pages.

## Batch 6b — correction: all dumbbells are pairs, RDL bar is ~1kg (6 Sep)
Pene corrected two things right after Batch 6 went out: every dumbbell weight is actually a matching PAIR (the 5kg set alone is two pairs, four dumbbells), not singles as first assumed — and the straight bar used for RDL/Deadlift weighs only about 1kg, much lighter than assumed. Week 15 updated accordingly:
- **Monday**: Bulgarian Split Squat back to a normal bilateral hold, now a real 9kg pair (was wrongly rebuilt as a single-dumbbell goblet-style hold in Batch 6).
- **Tuesday**: Shoulder Press (9kg pair) and Floor Press (10kg pair) both back to normal bilateral holds (were wrongly rebuilt as single-arm in Batch 6). Plank Pull Through bumped to a real 7kg pair.
- **Friday**: Renegade Row bumped to a real 7kg pair. Farmer Carry back to a normal two-hand carry at 2 x 12.5kg (was wrongly rebuilt as a single-arm Suitcase Carry in Batch 6).
- Romanian Deadlift and Barbell Deadlift weight labels now say "~1kg bar + plates" for clarity, still holding at Week 14's totals (20kg / 18-20kg) pending confirmation of exactly how many plates of each size she has for that bar — the 1kg bar figure alone doesn't say whether 20kg total is achievable or how much further it could go.
- The single-arm exercise variants added in Batch 6 (S006, C006, CD014) are left in the Exercise Library in case they're useful for deliberate unilateral variety later, they're just not used in Week 15 anymore.

**Testing**: re-ran the same Playwright checks — confirmed every corrected exercise now shows the right bilateral weight in both input boxes, confirmed zero unexpected console errors across all 5 pages.

## Batch 6 — Week 15 built from your real equipment list (6 Sep)
- **data.js** — Week 15 added (Mon 7, Tue 8, Fri 11 Sep — Wed/Thu moved to Friday for this week's work travel). Built directly from your real dumbbell/kettlebell/EZ bar/band list rather than round-number guesses:
  - Monday: Goblet Squat up to 12.5kg. Bulgarian Split Squat rebuilt as a single-dumbbell goblet-style hold at 9kg (it was written as a bilateral two-dumbbell hold, but the only matching PAIR you own is the 5kg set — this fix also means it can keep progressing past a 5kg-per-hand ceiling). Athletic Circuit and Core both add a round.
  - Tuesday: Push Up Block removed for good, per your call — Strength stays at 3 rounds rather than adding volume elsewhere to compensate. Shoulder Press and Floor Press rebuilt as single-arm (alternating each rep) for the same matched-pair reason as Monday's split squat — lets you use a real heavier dumbbell per rep. **Real correction worth knowing**: your EZ bar weighs about 13kg empty, more than the "10kg total" this block assumed for two weeks — so you've been lifting more than the app said. Numbers now start from that real baseline.
  - Friday (was Thursday): Conditioning Circuit deliberately 3 rounds, not 4 — your own note said the 4th round got cut for time but felt like enough anyway, so this matches your real capacity rather than being a step back. Farmer Carry rebuilt as a single-arm Suitcase Carry (swap arms each round) — the old "2 x 12kg" wasn't a weight or a pair you actually own; this version uses a real 15kg dumbbell. Renegade Row keeps its two-dumbbell hold, capped at your 5kg pair, progressing via a paused tempo instead of more load.
  - Band Face Pulls, Russian Twist, and Plank Pull Through now reference your actual band set (13.6kg) and Med Ball (4kg) instead of generic placeholders.
  - Three new exercise library entries added (S006, C006, CD014) for the single-arm variants.
- **Still pending your confirmation**: Romanian Deadlift (Monday) and Barbell Deadlift (Friday) both hold at their Week 14 numbers rather than progressing, because they depend on your "light bar"'s own unloaded weight, which wasn't in your equipment list — tell Claude that number and these get corrected precisely.
- **Week 16 not built yet** — depends on whether the Wed/Thu travel is just this week or recurs.

**Testing**: headless-browser (Playwright) against the real cloned repo — confirmed Week 15 shows Monday/Tuesday/Friday tabs (no Wednesday/Thursday); confirmed every redesigned exercise (goblet-style split squat, single-arm shoulder press and floor press, single-arm Suitcase Carry) renders with its correct weight in both Pene's and Jenna's input boxes; confirmed the Push Up Block is completely gone from Tuesday; confirmed the EZ bar correction note and real starting loads render; confirmed zero unexpected console errors across all 5 pages; confirmed the Progress page's export still builds correctly with Week 15 in the data.

## Batch 5 — full export feature + 7kg dumbbell fix (6 Sep)
- **progress.html** — new "Export everything for Claude" card at the top: a "📋 Copy everything" button and a "⬇️ Download as file" button, both producing the same document — equipment, notes, every fitness test result (merged with anything logged live), a per-week completed-workout summary, full per-exercise last/best history for both of you, modified versions in use, anything kept getting skipped, and your last 8 sessions. This replaces re-typing things into a Claude chat by hand. Equipment/notes now also update live on this page (previously only visible on the Tracker), and fitness test entries logged live are pulled in too, not just the ones baked into data.js.
- **data.js** — every "7.5 kg dumbbells" reference (Bulgarian Split Squat, Overhead Tricep Extension, Plank Pull Through, Renegade Row, and two week notes) corrected to "7 kg" — the actual dumbbell you have, not 7.5kg. This was wrong in Week 11 through Week 14.
- **progress.html / tracker.html** — fixed a real bug in `parseLoad()`: a weight written as "2 x 12 kg dumbbells" (e.g. Farmer Carry) was being read as "2" instead of "12" for personal-best tracking and the export/charts, since the old pattern grabbed the first number in the string rather than the actual per-item load. Now matches the "N x M kg" shape first.
- **tracker.html** — the Equipment & Notes panel's disclaimer now points to the new full export on the Progress page for the complete history and test results, and keeps its own quick "Copy for Claude" button for a fast equipment + recent-sessions brief mid-week.
- **stats.html** — added a one-line pointer to the new Progress export at the top of Fun Stats.

**Testing**: headless-browser (Playwright) verification — built the export text against seeded sample data (an archive entry with a "2 x 12 kg dumbbells" weight, confirmed it now reads 12kg not 2kg), confirmed the Copy button's clipboard content matches the built text exactly, confirmed the Download button triggers a real file download with the expected filename, confirmed no stale "7.5 kg" text remains anywhere on the Tracker page, and ran a full regression pass across all 5 pages (index/tracker/tests/progress/stats) confirming zero unexpected console errors (only the expected offline-Firebase noise and the optional audio files that don't exist yet, both already-documented and harmless).

## Batch 4 — Jenna in theme pink + energetic audio (23 Aug)
- **styles.css / tests.html** — Jenna's colour moved off amber (#C98500) to the theme's bright pink #F72585 (--coral-500). Still separates from Pene's purple on both hue and lightness, so charts stay readable.
- **tracker.html** — voice cues now have per-moment delivery profiles (hype / push / calm / count) and are read in beats rather than one flat line; 3-2-1 rising ticks before every phase change; the round-complete blip replaced with a rising chord; one shared AudioContext so iOS doesn't go silent mid-workout; bigger cue phrase pools.
- **Optional:** drop MP3s in an `audio/` folder and your own voice replaces the robot — see AUDIO-RECORDING-GUIDE.md in this zip.

## Batch 3 — home page said "Offline" (23 Aug)
- **index.html** — it never loaded firebase-sync.js, so the home screen's pill was *always* "Offline — saved here" even when sync was fine. Now loads the Firebase SDK + firebase-sync.js like the other pages.
- **app-shell.js** — the pill now shows a visible ⟳ so the force-refresh is discoverable; label shortened to "Offline".

## Batch 2 — stale-cache fix + reachable days (23 Aug)
- **sw.js** — cache name bumped to `pj-fitness-v3` (old cache is purged on activate) and HTML/JS now load NETWORK-FIRST with cache fallback. This is what caused a phone to keep showing an old tracker after an upload.
- **app-shell.js** — tap the sync pill in the header to force-refresh: clears the offline cache, unregisters the service worker, reloads from the server. Logged workouts are untouched.
- **tracker.html** — the "n done ✓" chip in the day row now reveals finished days, so a day is never unreachable; a finished day you reopen shows a clear note that it's a blank copy and the real numbers are archived.

## Batch 1 — completed weeks & condensed history
- **tracker.html** — completed weeks drop off the week tabs; "n done ✓" chip reveals them; Close week / Reopen week; Weeks 11 & 12 closed once automatically.
- **stats.html** — history condensed to one collapsible row per week.
- **firebase-sync.js** — `CloudSync.setCompletedDays` so reopening a week syncs.

## Unchanged but included (complete, consistent app)
index.html, tests.html, progress.html, data.js, styles.css, manifest.webmanifest

## On the phone after uploading
Open the app and tap the sync pill in the header → Force refresh. (Or: close the installed app, reopen twice.) After this upload, future changes appear on the next load with no clearing needed.
