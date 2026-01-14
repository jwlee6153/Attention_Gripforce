# Experiment Description

This folder contains the PsychoPy implementation of an experiment examining how
physical load (handgrip force) modulates attentional control during a visual search task.

The experiment combines a handgrip task with a visual search task and records both
behavioral responses and grip-force signals on a trial-by-trial basis.

---

## Experimental Tasks

### Handgrip Task

Participants squeeze a hand dynamometer with their left hand to maintain a target
level of grip force while performing the visual search task.

Physical load is manipulated using three conditions:

- **No load**: No required grip force (0% MVC)
- **Low load**: 5% of the participant’s Maximum Voluntary Contraction (MVC)
- **High load**: 40% of the participant’s MVC

A visual gauge is displayed during the handgrip task:
- A **horizontal line** indicates the target grip-force level.
- A **red bar** moves in real time according to the participant’s exerted grip force.

Grip force is continuously sampled via the LabQuest interface and converted to
percentage of MVC for online feedback and offline analysis.

---

### Visual Search Task

Following the handgrip phase, participants perform a visual search task.

- The search array consists of six letters arranged in a circular configuration.
- The target is either **“X”** or **“N”**, presented among distractors.
- Participants respond using the **right hand**:
  - **K key** for target “X”
  - **L key** for target “N”

Distractors are either **congruent** or **incongruent** with the target, allowing
assessment of distractor interference under different levels of physical load.

---

## Experimental Flow (Per Trial)

1. **Ready screen**  
2. **Handgrip phase**  
3. **Fixation**
4. **Visual search display**
5. **Response window**

---

## MVC Calibration and Practice

Before the main experiment, each participant’s MVC is measured across three trials.
The median grip force from each trial is computed, and the average of these medians
is used as the participant-specific MVC reference.

Participants then complete practice trials to familiarize themselves with producing
0%, 5%, and 40% MVC. Practice continues until each grip-force level is performed
accurately according to predefined criteria.





