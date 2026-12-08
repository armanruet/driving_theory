# Drive Luxembourg — Category B Theory Study Guide

An independent, offline-ready, mobile-friendly English study companion for Luxembourg's Category B driving theory exam, grounded in the **24 February 2025 consolidated Code de la Route**.

## What's Inside
- **12 structured reading lessons** covering signs, police injunctions (Art. 115), traffic lights & markings (Art. 109–110), priority & intersections, speed/distances, motorways/carpool lanes, vulnerable users & crossings, lighting & winter tyres, driver fitness & phone laws, vehicle safety & load overhangs, stopping/parking, emergencies, accompanied driving, trailers (B/B96/BE), and eco-driving.
- **249 illustrated road signs & supplementary panels** with instant search, family filters, Recognition mode, and a swipeable mobile viewer.
- **43 custom offline SVG visual diagrams** (police gestures, special lights, crossings, turning positioning, priority scenarios, emergency corridors, and dashboard warnings).
- **260 original practice questions** + **249-sign flashcard generator**, with Exam Simulation mode (54 questions / 30 min, shuffled options), Study mode, Topic Practice, Priority Visual Drill, and a browser-saved Mistake Bank.
- **French-on-signs decoder** and **Numbers revision** quick reference.

## Rebuilding Locally
All assets (CSS, JS, SVG diagrams, sign crops, and questions) compile into a single self-contained `index.html`:

```bash
python3 work/build.py
```

## Hosting on GitHub Pages
1. Push this repository to GitHub (`main` branch).
2. Open **Settings → Pages**.
3. Under **Build and deployment**, select **Deploy from a branch**, choose `main` and `/ (root)`, and click **Save**.

> Independent educational study guide — not affiliated with SNCA and not an official SNCA question bank. Always confirm current exam rules with SNCA and your driving school.
