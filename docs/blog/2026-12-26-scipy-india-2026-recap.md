---
blogpost: true
date: 2026-12-26
author: Srihari Thyagarajan, Agriya Khetarpal
category: Debrief
tags: [scipy-india-2026, conference, iit-madras, chennai]
description: SciPy India's conference came back for its fourteenth edition, with a day of workshops and a day of keynotes and talks at IIT Madras. Here's our recap of both days, the year of community building that got us there, and the people who made it happen.
og:image: _static/social/2026-12-26-scipy-india-2026-recap.jpg
og:image:alt: The SciPy India 2026 attendees and team in the T.T. Jagannathan Auditorium at IIT Madras
---

# SciPy India 2026 | Conference recap

_Srihari Thyagarajan_, _Agriya Khetarpal_

_Many thanks to the reviewers of this post for their editorial feedback and proofreading._

We're so glad to finally be writing this one! A little over a year ago, SciPy India was [a handful of us](https://scipy.in/2026/team) running online community calls and keeping the community going. On 19th–20th December 2026, we brought the conference back for its fourteenth edition at [IIT Madras](https://scipy.in/2026/venue) in Chennai (the first edition since 2021!).

Below is how it all came together, and what the two days looked like from where we stood. But first, a carousel of pictures to browse through:

<iframe src="https://embed.ente.io/?t=SDKPZTSSI3#9iMU9vAfG7iLXeF11eKoZzeWr6cxZc49vCQZxcQBHZ6F" width="100%" height="500" frameborder="0" allowfullscreen></iframe>

_These are from the A/V team that covered both days. Our volunteers and a few attendees were clicking away too, and their photos are in the [community album](https://albums.ente.com/?t=KQWRUKFMDN#6eakYTLqoyoy1Ep29P9rK5CPCAZzWbVQQ6vucLFTLxin)._

## From calls to a conference

It all started with our [first community call](https://scipy.in/blog/2025-07-26-community-call-1) in July 2025, which Rahul, Aditi, Jaidev and Agriya had planned back in June. The calls were there to build momentum for something closer at hand, the [FOSS in Science devroom](https://scipy.in/blog/2025-09-21-indiafoss-science-devroom) at IndiaFOSS 2025 in Bengaluru, and we'd run two of them by the time it came around. A conference was a much farther-off goal back then.

The devroom was packed with people who cared about open source in science as much as we did (people filled every seat in the hall, and plenty more stood at the back right till the end!), and seeing that many like-minded folks in one place gave us the push to start meeting people offline too. The [community calls](https://youtube.com/playlist?list=PLOGilj110olw7y7pgXCka76Po5pSyv_eG&si=AJFWqqCXi5MABLNc) carried on online through the end of the year, which made sense for a community spread across the country and still finding its feet.

In 2026, we pivoted to meeting people offline, and got a lot more bullish about it. The very first step was a collaboration with the BangPypers folks, a [joint meetup in Bengaluru](https://scipy.in/blog/2026-02-21-bangpypers-joint-meetup) in February. Shortly after came community booths at [PyConf Hyderabad](https://haleshot.github.io/posts/pyconf-hyd-experience) in March and [ChennaiFOSS](https://haleshot.github.io/posts/chennaifoss-2026-experience) in May. Part of the idea was to gauge interest in a full conference... and booth after booth, the answer was a pretty clear yes!! Last year we'd been at IndiaFOSS as part of a devroom; this year we came back with [a booth of our own](https://scipy.in/blog/2026-09-26-indiafoss-community-booth), this time to tell people about the conference.

Along the way, we also met Dr. Prabhu Ramachandran, who started SciPy India back in 2009 and led the [earlier editions](https://scipy.in/past-editions) at IIT Bombay, and he was glad to see us take this up and get SciPy India going again.

All of this ran in parallel with the conference work itself. We secured our venue at IIT Madras (a big thanks to Dr. Pranay Patil for this one!), reached out to potential speakers and sponsors, opened the call for proposals (with a couple of mentorship office hours for first-time speakers along the way), and spent many an evening reviewing submissions and shaping the programme. We got far more proposals than two days could hold, which made choosing between them the hardest part of the whole thing. Updates went out on the [conference news page](https://scipy.in/2026/news/) as we went, and a lot of the rest was emails. A _lot_ of emails.

## Day 1, 19 December: workshops

Workshops ran on the 19th, in three rooms at the Department of Physics, and the tickets sold out ahead of the day (?!). Full abstracts are on the [programme page](https://scipy.in/2026/programme/) (we sent each workshop's prerequisites and setup steps to attendees ahead of the day).

<table class="schedule-table">
<thead>
<tr><th>Room</th><th>Morning</th><th>Afternoon</th></tr>
</thead>
<tbody>
<tr>
<td><strong>210</strong></td>
<td colspan="2"><strong>Microwave Image Processing: SAR images, from Sentinel-1 to NISAR</strong> (invited workshop, in two parts)<br><small>Shubham Sharma, Julia White, Alex Lewandowski</small></td>
</tr>
<tr>
<td><strong>310</strong></td>
<td><strong>Asking "What If?": Hands-on Causal Analysis with pgmpy</strong><br><small>9:00 AM, Ankur Ankan</small></td>
<td><strong>From Sliders to Custom Widgets: Interactive Science in Jupyter</strong><br><small>1:00 PM, Darshan Kumar Paudyal, Anuj Kumar Singh</small></td>
</tr>
<tr>
<td><strong>226</strong></td>
<td><strong>Using LoRA-Tuned Teachers to Create Training Data for Edge-Ready Models</strong><br><small>9:30 AM, Vivek Mittal, Karan Singh</small></td>
<td><strong>Build, Automate &amp; Secure: IoT with CircuitPython</strong><br><small>1:30 PM, Gajendra Deshpande, Prakash Karekar</small></td>
</tr>
<tr class="break">
<td colspan="3">Lunch: 12:00 PM for Rooms 210 and 310, 12:30 PM for Room 226</td>
</tr>
</tbody>
</table>

Our [invited workshop](https://asf.alaska.edu/trainings/asf-sar-workshop-at-scipy-india-2026/) was a collaboration with the Alaska Satellite Facility (ASF), with [Julia White](https://www.linkedin.com/in/julia-white-6a80102a5/) and [Alex Lewandowski](https://www.linkedin.com/in/alex-lewandowski-22321916/) teaching it alongside our own Shubham Sharma, in two parts on either side of lunch. Over the day, it went from an introduction to remote sensing to NISAR (NASA-ISRO Synthetic Aperture Radar) data and working with it in Python. The [workshop materials](https://github.com/ASFOpenSARlab/SciPy_India_2026_ASF_SAR_Workshop_Cookbook) are on GitHub if you'd like to work through it yourself.

The other two rooms each had a morning and an afternoon session. You could learn pgmpy from the person who started it (Ankur maintains it!), build widgets with Darshan and Anuj, who both work on Jupyter and sit on the Jupyter Frontends council, work on edge-ready models with Vivek and Karan from Aftershoot, or get hands-on with CircuitPython boards with Gajendra and Prakash (many of you will know Gajendra from PyCon India and BelPy!!).

## Day 2, 20 December: keynotes, talks and posters

On the 20th, we moved to the IC&SR building, with two tracks running side by side in its two auditoriums (the campus deer got their fair share of photos on the walk over, and Chennai's December weather was kind to us too!).

<table class="schedule-table">
<thead>
<tr><th>Time</th><th>Hall 1: T.T. Jagannathan Auditorium</th><th>Hall 2: A.M.M. Arunachalam Auditorium</th></tr>
</thead>
<tbody>
<tr class="keynote"><td>9:15 AM</td><td colspan="2"><strong>Keynote: 18 years of SciPy: Building Trust, Community, and Open Source in the Age of AI</strong><br><small>Dharhas Pothina</small></td></tr>
<tr class="break"><td>10:00 AM</td><td colspan="2">Tea and coffee</td></tr>
<tr><td>10:10 AM</td><td>Bridging Variational Priors and Deep Networks<br><small>G Pavithra</small></td><td>cppjit: Accelerating Python using C++<br><small>Vipul Cariappa, Aaron Jomy</small></td></tr>
<tr><td>10:45 AM</td><td>Inside NumPy's <code>np.bitwise_count</code><br><small>Ganesh Kathiresan</small></td><td>Train in Your Tab: PyTorch, JAX and ML Compilers in the Browser<br><small>Anutosh Bhat</small></td></tr>
<tr><td>11:20 AM</td><td>Research behind the walls: democratising access to Indian research<br><small>Lakshmanan Nataraj, Sahas Vivek</small></td><td>What Do Neural Networks Learn About Fluid Flow?<br><small>Abel George Abraham</small></td></tr>
<tr class="keynote"><td>11:55 AM</td><td colspan="2"><strong>Keynote: Beyond Deep Learning: JAX as a Scientific Computing Engine</strong><br><small>Usha Rengaraju</small></td></tr>
<tr class="break"><td>12:40 PM</td><td colspan="2">Lunch and group picture</td></tr>
<tr class="keynote"><td>1:30 PM</td><td colspan="2"><strong>Keynote: Towards Predictive Geoinformatics: SciPy-FOSS4G Synergies</strong><br><small>Venkatesh Raghavan</small></td></tr>
<tr><td>2:20 PM</td><td>National surveys of India for one and all<br><small>Saket Choudhary</small></td><td>wgblas: A BLAS library on WebGPU<br><small>Manit Roy</small></td></tr>
<tr><td>2:55 PM</td><td>Mirror, Mirror on the Wall: Inside LLM Text Watermarking<br><small>Stuti Jain, Palak Jain</small></td><td>Lazy Is Fast: Registries and Scoped Caches for Feature Pipelines<br><small>Sharat Gujamagadi</small></td></tr>
<tr><td>3:30 PM</td><td>Beyond the First Minimum: Molecular Structure Search with PyAR<br><small>Anoop Ayyappan</small></td><td>eSim: Open-Source Electronic Design Automation with Python and SciPy<br><small>Sumanto Kar, Varadharam R S</small></td></tr>
<tr class="break"><td>4:00 PM</td><td colspan="2">Tea and coffee</td></tr>
<tr><td>4:10 PM</td><td>Compiling Guardrails: LLM Safety Checks with <code>torch.compile</code><br><small>Aheli Poddar, Arkadip Maitra</small></td><td>Aboard the Ship of Theseus: SciPy's voyage to WebAssembly<br><small>Agriya Khetarpal</small></td></tr>
<tr><td>4:45 PM</td><td>NumPy-QuadDType: 128-bit floats for NumPy<br><small>Swayam Singh</small></td><td>Rethinking Scientific Computing with Python at Scale: 100 Million Cells with CyteArc<br><small>Gautam Ahuja</small></td></tr>
<tr><td>5:30 PM</td><td colspan="2"><strong>Closing remarks, then the poster session</strong></td></tr>
</tbody>
</table>

Our first keynoter was Dharhas Pothina, and it was a homecoming of sorts: he did his BTech in Aerospace Engineering right here at IIT Madras. People had quite a few questions after his talk (you'll spot that in the recording too), and plenty of them caught up with him later in the day too. Usha's keynote took JAX past deep learning and into scientific computing, and after lunch, Prof. Raghavan ("Venka" to many) took us through where SciPy and the FOSS4G community meet. It left a few of us wondering what a SciPy for Asia at large could look like (one for another day, perhaps!).

Two of the talks were on NumPy itself. Ganesh, who has contributed to NumPy since 2020, took us through the 27 months, two pull requests and 77 review comments it took to get `np.bitwise_count` merged, and why a change to something as core as NumPy needs that much back and forth (worth remembering these days, when plenty of people want their changes in by yesterday). Swayam spoke about [numpy-quaddtype](https://cfp.scipy.in/scipy-india-2026/talk/GUCU8Z/), a 128-bit float type that gives you the same precision on every machine, unlike `longdouble`, which changes from one platform to the next.

The browser came up more than once. Agriya walked through how many hands it took to get SciPy running in [WebAssembly](https://cfp.scipy.in/scipy-india-2026/talk/VEQMKF/) through Pyodide, Anutosh trained PyTorch and JAX models inside a [browser tab](https://cfp.scipy.in/scipy-india-2026/talk/BHGSSW/) with JupyterLite and WebGPU, and Manit showed [wgblas](https://cfp.scipy.in/scipy-india-2026/talk/NAJNPM/), his take on a BLAS library for WebGPU. On the performance side, Vipul and Aaron showed [cppjit](https://cfp.scipy.in/scipy-india-2026/talk/DALAKL/), which writes the glue code for calling C++ from Python so you don't have to, and Sharat showed how registries and [scoped caches](https://cfp.scipy.in/scipy-india-2026/talk/PFKPKM/) kept a wafer-inspection feature pipeline fast as its list of features kept growing.

Plenty of talks came straight from the sciences. Pavithra brought classical convex regularisation into deep networks for [image deblurring](https://cfp.scipy.in/scipy-india-2026/talk/BWJMQD/), Abel looked at what autoencoders learn when they compress [fluid-flow](https://cfp.scipy.in/scipy-india-2026/talk/3SFJ9A/) simulations, and Anoop showed how [PyAR](https://cfp.scipy.in/scipy-india-2026/talk/JKYYKX/) searches for molecular structures past the first energy minimum, with water clusters as the example. Sumanto and Varadharam paired [eSim](https://cfp.scipy.in/scipy-india-2026/talk/XG3MFJ/), the open-source EDA tool from FOSSEE at IIT Bombay, with NumPy and SciPy for circuit design, and Gautam showed how [CyteArc](https://cfp.scipy.in/scipy-india-2026/talk/FEYNJM/) works with 100 million cells without needing a full local copy of the data.

A few talks looked at data and AI out in the world. Saket made India's [national surveys](https://cfp.scipy.in/scipy-india-2026/talk/38YBSW/) something you can analyse on a laptop, Lakshmanan and Sahas showed [SARAL AI](https://cfp.scipy.in/scipy-india-2026/talk/RCC8MK/), which turns Indian research papers into reels, videos and podcasts for people outside the field, Stuti and Palak built an LLM [text watermark](https://cfp.scipy.in/scipy-india-2026/talk/YRTSN8/) and then tried their best to break it, and Aheli and Arkadip ran LLM [safety checks](https://cfp.scipy.in/scipy-india-2026/talk/YBSBSG/) inside the model's compiled forward pass with `torch.compile`.

Looking back at the programme as a whole, we're quite proud of how much of our call for proposals it ended up covering: scientific computing in the sciences and engineering, numerical and visualisation tools, AI and machine learning, high-performance computing, and maintainers talking about the tools so many of us use every day. Getting a lineup this varied, with talks this good, made all the time and effort we put into reviewing worth it.

Our seven posters were up through the day and drew people in between talks, and they also had a dedicated slot at 5:30 PM, with plenty of conversations going on around each one:

- Ahanaf Aziz built an open Python model of what orbital AI [data centres](https://cfp.scipy.in/scipy-india-2026/talk/PKHTFM/) would cost in mass, money and night sky.
- Aryaman Bahl and Tanisha Pal tested [topological claims](https://cfp.scipy.in/scipy-india-2026/talk/ZAYDXA/) in single-cell perturbation data.
- Neegar Naushaba Iqbal presented [Rutuja](https://cfp.scipy.in/scipy-india-2026/talk/EW3NK8/), an R package for robust inference in climate–health modelling.
- GiGi Koneti went inside [Neural-LAM](https://cfp.scipy.in/scipy-india-2026/talk/VK7DMX/), which uses graph neural networks for high-resolution weather prediction.
- Piyush Panwar and Anup Sharma explored inference-time techniques for [child speech](https://cfp.scipy.in/scipy-india-2026/talk/JDQUPR/) recognition.
- Saswat Susmoy used [reservoir computing](https://cfp.scipy.in/scipy-india-2026/talk/TQTNFZ/) on scientific time series, training only the readout.
- Aniket Singh Yadav took napari's [type hints](https://cfp.scipy.in/scipy-india-2026/talk/MM8KFC/) from `Any` to certainty.

We hope everyone enjoyed it as much as we did... and going by the responses to our post-event feedback form (which Srihari may have nudged all of you about a few too many times, ha), it seems a lot of you did!!

## Running our biggest event yet

We'd organised [meetups and booths](https://scipy.in/events/#past-events) before, albeit nothing close to a conference of this size, so a fair bit of it was learnt on the go. The biggest lesson? Just how much an event like this rests on its volunteers. We worked with a great little team of volunteers, who took care of registrations, merch and speaker intros, and pitched in ad hoc on whatever came up across both days: Vivek Yadav, Shalini Sharma, Snigdha S, Murugan Santhosh, Kameshwaran B, Abhishek Sharma, Abel Abraham, Swayam Singh, Somsubhra, and Yash. Abel and Swayam managed all of this while giving talks of their own too (as did Agriya, for that matter)! We're very grateful to every one of them.

We will be back next year, with an even bigger edition!

## Recordings, coming soon

Session recordings will go up on our [YouTube channel](https://www.youtube.com/@scipy-india) soon, and we'll share them on our socials as they come out. Stay tuned!

## Thank you, all of you

To every speaker, workshop instructor, poster presenter and attendee alike: thank you for spending your weekend with us.

To our volunteers: none of this works without you, and you made it look easy.

Thanks to IIT Madras for hosting us, to [our sponsors](https://scipy.in/2026/sponsor#current-sponsors) Quansight, M37Labs, Essentia.dev and OpenTeams, to the Python Software Foundation and the FOSS United Foundation for their event grants, to the RSE Asia Association and JetBrains as community partners, and to pretalx and AFROST for backing us as tooling and institutional sponsors, providing us with critical infrastructure and fiscal hosting support.

A year ago, all we had was a devroom and a hunch. Now there's a conference behind us, and a community that has grown well past those first few calls. If you'd like to be part of whatever comes next (speaking, volunteering, or just hanging around), come say hi on [Zulip](https://zulip.scipy.in).

See you at the next one (⚆_⚆)
