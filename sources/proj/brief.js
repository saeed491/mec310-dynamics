const L = require("/home/claude/course/assign_lib.js");
const { TextRun, Paragraph, PageBreak, RED, NAVY, BLUE, FONT, P, PART, gap, probHead, box, infoTable, simpleTable, img, titleBlock, makeDoc, S, INSTR, CAPTION, write } = L;
const H = (t) => new Paragraph({ spacing: { before: 220, after: 100 }, keepNext: true, children: [new TextRun({ text: t, bold: true, color: NAVY, size: 26, font: FONT })] });
const B = (t) => P("•  " + t, { indent: { left: 360, hanging: 220 }, spacing: { after: 50 } });
const out = [];
out.push(...titleBlock("COURSE PROJECT  —  PORT MACHINERY DYNAMICS", false));
out.push(infoTable([
  ["Course:", "MEC 310 – Dynamics", "Weight:", "15% of the course"],
  ["Instructor:", "Dr. Muhammad Saeed", "Teams:", "3–4 students"],
  ["Announced:", "Monday 11 January 2027 (Session 3)", "Due:", "Wednesday 10 February 2027 (Session 12)"],
  ["CLOs:", "CLO 7 (computational software), with CLO 1–6", "Tools:", "Python (Google Colab) + one simulation package"],
]));
out.push(gap(100));
out.push(H("1. The Idea"));
out.push(P("Abu Dhabi's ports run on machines whose safety and speed are set by dynamics: cranes that must not swing their loads, fenders that must absorb a 60 000 t ship, lifeboats that fall 20 m into the sea, engines and luffing jibs. In this project your team takes one real machine, models it by hand and in Python, finds the range of conditions in which it works safely (its **operating window**), and checks your model against a professional simulation package."));
out.push(P("Each option uses methods from the course. Options 1–3 use particle dynamics, which you will have met by Session 6; you can start straight away. Options 4–5 use rigid-body kinematics, taught in Sessions 9–10; teams that choose them start with the geometry in Python and add velocities and accelerations after 1 February."));

out.push(H("2. Timeline"));
out.push(simpleTable(["Session", "Date", "Milestone", "What you hand in"], [
  ["S3", "Mon 11 Jan", "Project announced", "Form teams of 3–4 by S4"],
  ["S5", "Mon 18 Jan", "Proposal", "One page: team, option, plan, who does what"],
  ["S8", "Wed 27 Jan", "Progress check 1", "Hand analysis of the base case + first Python model (5-minute talk)"],
  ["S10", "Wed 3 Feb", "Progress check 2", "Parameter study + first software results (5-minute talk)"],
  ["S12", "Wed 10 Feb", "Final", "Report (≤ 12 pages), Colab notebook, 10-minute presentation, peer evaluation"],
], [1100, 1700, 2600, 5066]));
out.push(P("The progress checks are short and informal: their purpose is feedback, and they count towards the Process mark in the rubric.", {}, { italics: true, size: 19 }));

out.push(H("3. What Every Team Delivers"));
[ "**Hand analysis** of the base case, with free-body diagrams, using the methods of the course. It must reproduce the check values given for your option.",
  "**Python model** in Google Colab. Use the course library mec310dyn and your own functions. It must reproduce your hand analysis, then go further: time histories, and a **parameter study** over the ranges given.",
  "**Operating window and recommendation.** From the parameter study, state the conditions in which the machine is safe or meets its target, and make one engineering recommendation.",
  "**Software check.** Model the base case in one of SolidWorks Motion, MATLAB Simulink/Simscape, ANSYS Rigid Dynamics or COMSOL Multibody, and compare it with your Python results. Explain any difference larger than 5%.",
  "**Report** of at most 12 pages (plus appendices): problem, model and assumptions, hand analysis, Python model, software check, operating window, recommendation, references. Include the notebook link.",
  "**Presentation** of 10 minutes plus 5 minutes of questions. Every member presents a part and must be able to answer questions on any part.",
  "**Peer evaluation**, confidential, on the form provided.",
].forEach((t, i) => out.push(P(`${i + 1}.  ${t}`, { indent: { left: 360, hanging: 300 }, spacing: { after: 60 } })));

const OPT = [
  { n: 1, t: "Ship-to-Shore Crane: Stopping the Load from Swinging", fig: ["fig_p1.png", 4.6, 2.38], cap: "The container swings below the trolley as it accelerates",
    data: "Container 40 t; trolley 30 t; trolley travel 30 m; maximum trolley speed 3.5 m/s; hoist rope length L = 10–35 m; trolley acceleration a = 0.2–1.0 m/s².",
    tasks: ["Model the container as a pendulum hanging from the accelerating trolley. Derive the equation of motion for the sway angle θ, and the rope tension.",
      "Simulate a full move: accelerate, cruise, decelerate, stop. Find the residual sway angle after the trolley stops, and the peak rope tension.",
      "Parameter study over L and a. Find the operating window in which the residual sway stays below 1°, and the shortest move time inside it.",
      "Recommend an acceleration profile (for example, timing the acceleration to a multiple of the pendulum period) and show its effect."],
    check: "L = 20 m, a = 0.3 m/s² gives a residual sway of 0.87°; L = 10 m with the same a gives 6.6°. The pendulum period is 6.34 s at L = 10 m and 11.9 s at L = 35 m.",
    topics: "Topics 03–05 (tangential–normal components, Newton's second law, energy)" },
  { n: 2, t: "Ship Berthing: Choosing the Fender", fig: ["fig_p2.png", 4.6, 2.38], cap: "A ship berths against the quay fenders",
    data: "Ship 60 000 t; added-mass coefficient C_{m} = 1.6; eccentricity factor C_{e} = 0.4–0.7; berthing speed 0.10–0.25 m/s. Fender: height H = 1.6 m, rated reaction R = 2.0 MN, with the normalised reaction–deflection curve below.",
    tasks: ["Find the berthing energy E = ½ M C_{m} C_{e} v² for the base case, and the fender deflection and reaction from the area under the fender curve.",
      "Integrate the equation of motion of the ship against the fender to get deflection, reaction and deceleration against time. Find the berthing impulse and the contact time.",
      "Parameter study over v and C_{e}. Find the operating window in which the fender stays within its rated deflection (72% of H).",
      "Recommend a maximum berthing speed for the pilots, and say whether a larger fender is needed."],
    check: "v = 0.15 m/s, C_{e} = 0.5 gives E = 540 kJ, deflection 0.436 m and reaction 1.94 MN. The fender absorbs 1952 kJ at 72% deflection.",
    topics: "Topics 05–06 (work of a varying force, energy, impulse and momentum)",
    table: [["Deflection (% of H)", "0", "5", "10", "15", "20", "25", "30", "35", "40", "45", "50", "55", "60", "65", "70", "72"], ["Reaction (fraction of R)", "0", ".31", ".55", ".74", ".87", ".95", ".99", "1.00", ".99", ".97", ".95", ".95", ".97", "1.00", "1.06", "1.10"]] },
  { n: 3, t: "Free-Fall Lifeboat Launch", fig: ["fig_p3.png", 4.6, 2.55], cap: "The lifeboat slides down the stern ramp and falls into the sea",
    data: "Lifeboat 8 t; ramp length 6 m at 35° (range 30–45°); μ_{k} = 0.05 on the ramp; ramp exit 20 m above the sea (range 10–30 m); entry deceleration time about 0.25 s.",
    tasks: ["Find the speed at the end of the ramp (work and energy) and the flight to the water (projectile motion): time, horizontal distance from the stern, and the entry speed and angle.",
      "Estimate the average deceleration during water entry with impulse and momentum, in g.",
      "Parameter study over the drop height and the ramp angle. Find the operating window in which the boat lands clear of the hull (at least 8 m out) and the entry deceleration stays below 10 g.",
      "Recommend a ramp angle and the highest safe drop height, and discuss the effect of the ship's trim (the ramp angle changing by ±5°)."],
    check: "Base case: ramp exit 7.92 m/s; flight 1.61 s; lands 10.4 m from the stern; enters at 21.3 m/s, 72.3° below the horizontal; average deceleration 8.7 g.",
    topics: "Topics 03–06 (projectiles, friction, energy, impulse)" },
  { n: 4, t: "Harbour Generator Engine: Piston Dynamics", fig: ["fig_p4.png", 4.4, 1.96], cap: "Slider-crank of a diesel generator",
    data: "Crank r = 0.2 m; connecting rod l = 0.8 m; piston 50 kg; speed 600 rpm (range 300–750 rpm).",
    tasks: ["Position analysis: piston position against crank angle (start this straight away, with geometry only).",
      "Velocity and acceleration of the piston, exactly and with the common approximation a ≈ −rω²(cos θ + (r/l) cos 2θ). Compare the two.",
      "Inertia force of the piston against crank angle and speed. Parameter study over rpm and r/l: find where the peak inertia force exceeds 40 kN.",
      "Recommend an operating speed range and the effect of a longer connecting rod."],
    check: "At top dead centre, a = −rω²(1 + r/l) = −987 m/s², so the inertia force is 49.3 kN; the maximum piston speed is 12.95 m/s.",
    topics: "Topics 08–09 (rigid-body kinematics and kinetics) — taught 1–3 February" },
  { n: 5, t: "Level-Luffing Crane: Keeping the Hook Level", fig: ["fig_p5.png", 4.6, 2.46], cap: "A crossed four-bar linkage keeps the hook nearly level while the jib luffs",
    data: "Crossed four-bar: ground AD = 20 m, arms AB = DC = 25 m, coupler BC = 10 m, hook at the midpoint of BC, load 25 t; arm angle φ from 40° to 80°; luffing speed φ̇ = 0.05 rad/s.",
    tasks: ["Position analysis: the hook path as φ goes from 40° to 80° (geometry only; start straight away).",
      "Hook velocity and acceleration at constant φ̇ (relative velocity or instantaneous centre).",
      "Find how level the hook path is, and the horizontal reach. Parameter study: change BC or AB by ±10% and find the design with the levelest path over the widest reach.",
      "Recommend a linkage design, and estimate the work the luffing drive does on the load (it should be almost zero if the path is level)."],
    check: "The hook stays at a height of 20.00–20.05 m (within 4.9 cm) while its reach changes from 2.3 m to 16.1 m.",
    topics: "Topic 08 (rigid-body kinematics) — taught 1 February" },
];
for (const o of OPT) {
  out.push(new Paragraph({ children: [new PageBreak()] }));
  out.push(probHead(`Option ${o.n}:  ${o.t}`, o.n <= 3 ? "[start now]" : "[start with geometry]"));
  out.push(img(o.fig[0], o.fig[1], o.fig[2]));
  out.push(CAPTION(`Figure P${o.n}.`, o.cap));
  out.push(P(`**Data.** ${o.data}`));
  if (o.table) { const d = o.table[0].slice(1), r = o.table[1].slice(1);
    out.push(simpleTable(["Deflection (% of H)", ...d.slice(0, 8)], [["Reaction (× R)", ...r.slice(0, 8)], ["**Deflection (% of H)**", ...d.slice(8).map((x) => `**${x}**`)], ["Reaction (× R)", ...r.slice(8)]], [2066, ...Array(8).fill(1050)])); }
  out.push(S("Tasks"));
  o.tasks.forEach((t, i) => out.push(PART(`(${"abcd"[i]})  ${t}`)));
  out.push(box([P(`**Check values for your model.** ${o.check}`, { spacing: { after: 30 } }), P(`**Course topics used:** ${o.topics}.`, { spacing: { after: 0 } })], "EBF3FB", "9DC3E6"));
}
out.push(new Paragraph({ children: [new PageBreak()] }));
out.push(H("4. Assessment Rubric (100 marks, 15% of the course)"));
out.push(simpleTable(["Component", "Marks", "Excellent (full marks)", "Weak (under half)"], [
  ["Hand analysis", "30", "Correct FBDs and equations; reproduces the check values; assumptions stated", "Errors in the principles; check values not reached"],
  ["Python model and parameter study", "25", "Clean notebook that runs; reproduces the hand results; clear operating window", "Notebook fails or only repeats the hand calculation"],
  ["Software check", "15", "Base case modelled; within 5% of Python, or differences explained", "No comparison, or large differences unexplained"],
  ["Report", "15", "Clear, concise, figures labelled, sound recommendation", "Missing sections; results without interpretation"],
  ["Presentation", "10", "Every member presents; answers questions confidently", "Read from slides; cannot explain own results"],
  ["Process and peer evaluation", "5", "Proposal and both progress checks on time; fair peer ratings", "Missed checkpoints"],
], [2600, 900, 3700, 3266]));
out.push(gap(80));
out.push(H("5. Rules"));
[ "Each team works on one option. Two teams may choose the same option, but they must work independently.",
  "Individual marks can be adjusted by up to ±20% based on the peer evaluation and the questions at the presentation.",
  "You may use AI tools to help with code or wording, but you must say where in the report, and you must be able to explain every line of your notebook. Copying from another team or from the internet is plagiarism under the ADU Academic Integrity Policy.",
  "Late reports lose 10% per day. The presentation cannot be moved except for an approved excuse.",
].forEach((t) => out.push(B(t)));
out.push(gap(60));
out.push(box([P("**Getting started.** Open the project starter notebook (course app → Project), choose your option, and run the base case. Its check values are printed beside your results, so you know at once whether your model is on track.", { spacing: { after: 0 } })], "F0F7EE", "00B050"));
write(makeDoc(out, "Course Project — Port Machinery Dynamics"), "MEC310_Project_Brief.docx");
