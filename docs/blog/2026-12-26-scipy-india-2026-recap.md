---
blogpost: true
date: 2026-12-26
author: Srihari Thyagarajan, Agriya Khetarpal
category: Debrief
tags: [scipy-india-2026, conference, iit-madras, chennai]
description: SciPy India's conference came back for its fourteenth edition, with a day of workshops and a day of keynotes and talks at IIT Madras. Here's our recap of both days, the year of community building that got us there, and the people who made it happen.
---

# SciPy India 2026 | Conference recap

_Srihari Thyagarajan_, _Agriya Khetarpal_

We're so glad to finally be writing this one!! A little over a year ago, SciPy India was [a handful of us](https://scipy.in/2026/team) running community calls and keeping the community going. On 19 and 20 December 2026, we were able to bring the conference back for its fourteenth edition, at [IIT Madras](https://scipy.in/2026/venue) in Chennai (the first edition since 2021!).

Below is how it all came together, and what the two days looked like from where we stood. But first, a carousel of pictures to browse through:

<iframe src="https://embed.ente.io/?t=SDKPZTSSI3#9iMU9vAfG7iLXeF11eKoZzeWr6cxZc49vCQZxcQBHZ6F" width="100%" height="500" frameborder="0" allowfullscreen></iframe>

_These are from the A/V team that covered both days. Our volunteers and a few attendees were clicking away too, and their photos are in the [community album](https://albums.ente.com/?t=KQWRUKFMDN#6eakYTLqoyoy1Ep29P9rK5CPCAZzWbVQQ6vucLFTLxin)._

## From calls to a conference

It all started at IndiaFOSS 2025 in Bengaluru, where a few of us, before we were even a team, [took part in the FOSS in Science devroom](https://scipy.in/blog/2025-09-21-indiafoss-science-devroom). The room was packed with people who cared about open source in science as much as we did (people filled every seat in the hall, and plenty more stood at the back right till the end!), and seeing that many like-minded folks in one place made us want to keep the momentum going.

We kept that going online at first, which made sense for a community spread across the country and still finding its feet. Our [monthly community calls](https://youtube.com/playlist?list=PLOGilj110olw7y7pgXCka76Po5pSyv_eG&si=AJFWqqCXi5MABLNc) ran from July 2025 through the end of the year.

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

Our [invited workshop](https://asf.alaska.edu/trainings/asf-sar-workshop-at-scipy-india-2026/) was a collaboration with the Alaska Satellite Facility (ASF), with [Julia White](https://www.linkedin.com/in/julia-white-6a80102a5/) and [Alex Lewandowski](https://www.linkedin.com/in/alex-lewandowski-22321916/) from ASF teaching it alongside our own Shubham Sharma, in two parts on either side of lunch. Over the day, it went from what SAR data even is to picking the right satellite for a problem and working with it in Python.

The other two rooms each had a morning and an afternoon session. You could learn pgmpy from the person who started it (Ankur maintains it!), build widgets with Darshan and Anuj, who both work on Jupyter and sit on the Jupyter Frontends council, work on edge-ready models with Vivek and Karan from Aftershoot, or get hands-on with CircuitPython boards with Gajendra and Prakash (many of you will know Gajendra from PyCon India!!).

## Day 2, 20 December: keynotes, talks and posters

On the 20th, we moved to the IC&SR building, with two tracks running side by side in its two auditoriums (the campus deer got their fair share of photos on the walk over, and Chennai's December weather was kind to us too!).
