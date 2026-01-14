# Attention_Gripforce

PsychoPy experiment for investigating how physical load (handgrip force) modulates attentional control during a visual search task.

This repository provides the experimental implementation and supporting files for running the study. 

---

## Overview

Participants maintain different levels of handgrip force while performing a visual search task. The study tests whether physical load changes the impact of distractors on performance (accuracy and reaction time), reflecting changes in attentional control.

---

## Key Features

- Handgrip force acquisition using a dynamometer and LabQuest interface
- Real-time visual gauge feedback (target line + red force bar)
- Visual search task with congruent/incongruent distractors
- Trial-level logging of behavioral responses and grip-force summaries (e.g., medians)

---

## Technology Stack

- Experiment runtime: PsychoPy (Builder + Python)
- Handgrip sensor: Vernier Hand Dynamometer (HD-BTA)
- Data acquisition: Vernier LabQuest interface

Note: Proprietary hardware (LabQuest + dynamometer) is required to run the grip-force components.

---

## Repository Structure

- `experiment/` – PsychoPy experiment implementation  
  - `Grip_Search_EXP.py` – Main experiment script  
  - `Grip_Search_EXP.psyexp` – PsychoPy Builder file  
  - `condition.xlsx` – Trial conditions for the main experiment  
  - `condition_practice.xlsx` – Trial conditions for the practice phase  
  - `images/` – Visual materials used in the experiment 
- `analysis/` – Notes related to statistical analysis  

---

## Important Notes

- This repository provides the experimental implementation only.  
  Detailed experimental procedures are documented separately.

- Raw participant data are **not included** in this repository due to IRB and privacy considerations.

- Running the experiment requires proprietary hardware (Vernier hand dynamometer and LabQuest interface).

