<div align="center">

<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/banner-mobile-static.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-static.svg">
  <source media="(max-width: 600px)" srcset="assets/banner-mobile.svg">
  <img src="assets/banner.svg" width="100%" alt="Jaciana Barbosa — Computer Scientist, Software Developer, Citizen Astronomer">
</picture>

<p>
<a href="#about-me"><picture><source media="(prefers-color-scheme: light)" srcset="assets/navigation/about-light.svg"><img src="assets/navigation/about.svg" height="34" alt="About"></picture></a>
<a href="#front-end"><picture><source media="(prefers-color-scheme: light)" srcset="assets/navigation/projects-light.svg"><img src="assets/navigation/projects.svg" height="34" alt="Projects"></picture></a>
<a href="#technologies--practice"><picture><source media="(prefers-color-scheme: light)" srcset="assets/navigation/skills-light.svg"><img src="assets/navigation/skills.svg" height="34" alt="Skills"></picture></a>
<a href="#lets-connect"><picture><source media="(prefers-color-scheme: light)" srcset="assets/navigation/contact-light.svg"><img src="assets/navigation/contact.svg" height="34" alt="Contact"></picture></a>
</p>

</div>

## About me

I build **React and TypeScript interfaces**, informed by seven years designing them. Around 13 years across the software lifecycle, and a bachelor's degree in Computer Science from IFCE.

Working across both sides means I arrive at implementation with the interaction already thought through: what the component has to absorb, where the state belongs, which edge cases the design left open. Fewer round trips, fewer surprises late.

Outside work I write scientific software and do citizen astronomy. Also: cats, beach days and the cosmos.

## Front-end

Component architecture that survives contact with changing requirements: interfaces broken into pieces that can be reused and tested, state kept where it belongs, REST integrations that handle the slow and failing cases as deliberately as the happy one.

Seven years in UX before this shapes how I get there. I read a design for what it leaves unsaid — the empty state, the error, the field someone will paste a novel into — and settle those before they become rework.

<!-- Projects go here, each in this shape:

### Project name

One sentence on the problem it solves.

**Built with:** React · TypeScript · Vite

[Source code](url) &nbsp; · &nbsp; [Live demo](url)

-->

## Scientific computing

### Lia — Astronomical image analysis

**Python · Open source · In development**

Finding a moving object in a sequence of telescope images means separating it from fixed stars and from artifacts that look just like it. Lia **ranks the candidates worth a human's attention**, so review time goes to the plausible ones first.

<a href="https://github.com/jacianabarbosa/lia-astrometry">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (max-width: 600px)" srcset="assets/project-lia-mobile-static.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/project-lia-static.svg">
    <source media="(max-width: 600px)" srcset="assets/project-lia-mobile.svg">
    <img src="assets/project-lia.svg" width="100%" alt="Lia: conceptual illustration of a moving object across four frames. Open the project repository.">
  </picture>
</a>

<p><sub>Conceptual illustration of the four-frame workflow.</sub></p>

It reads FITS files, detects sources, corrects the astrometry against Gaia DR3 and scores what moves consistently across frames. The methodology is written down and the scoring is covered by tests — on this kind of problem, a ranking nobody can audit is not worth much.

It feeds manual review in Astrometrica. It does not confirm discoveries, and is not meant to.

**Built with:** Python · Astropy · Photutils · NumPy · SciPy

[Source code](https://github.com/jacianabarbosa/lia-astrometry) &nbsp; · &nbsp; [Methodology](https://github.com/jacianabarbosa/lia-astrometry/blob/main/docs/methodology.md) &nbsp; · &nbsp; [Tests](https://github.com/jacianabarbosa/lia-astrometry/tree/main/tests)

## Technologies & practice

**Languages** · TypeScript, JavaScript, Python. Some Flutter and Java.

**Front-end** · React, React Router, HTML and CSS. Vite and Vitest.

**Design** · Figma, design systems, prototyping. Requirements analysis and usability review.

## Let's connect

For software development opportunities, project collaborations or conversations about front-end and UX, get in touch.

<p align="center">
<a href="https://www.linkedin.com/in/jacianabarbosa/"><picture><source media="(prefers-color-scheme: light)" srcset="assets/social/linkedin-light.svg"><img src="assets/social/linkedin.svg" height="40" alt="LinkedIn"></picture></a>
&nbsp;
<a href="https://www.instagram.com/jacibarbosas/"><picture><source media="(prefers-color-scheme: light)" srcset="assets/social/instagram-light.svg"><img src="assets/social/instagram.svg" height="40" alt="Instagram"></picture></a>
&nbsp;
<a href="mailto:jacianabarbosas@gmail.com"><picture><source media="(prefers-color-scheme: light)" srcset="assets/social/email-light.svg"><img src="assets/social/email.svg" height="40" alt="Email"></picture></a>
</p>

<div align="center">

<p><sub>Banner photograph: <a href="https://esahubble.org/images/heic1520a/">Veil Nebula</a> — NASA, ESA, Hubble Heritage Team · <a href="https://esahubble.org/copyright/">CC BY 4.0</a> · cropped and colour-adjusted. Earth: <a href="https://science.nasa.gov/svs/the-blue-marble-from-apollo-17-101/">NASA / Apollo 17</a>.</sub></p>

*Made on a pale blue dot.*

</div>
