# **Perception Challenge: Attention and Tracking**

## **Objective**

Build the part of a character that decides **who to look at, where to aim, and when to let go**, running live on a laptop.

For this exercise, the laptop camera is the lamp's eye. There is no lamp hardware: the head is represented by two commanded angles, `yaw` and `pitch`, displayed on the screen.

This is not a person-detector exercise. An off-the-shelf person, face, or pose detector is expected. The challenge is turning imperfect, lower-rate perception into a stable attention policy and a smooth 30 Hz head-command stream.

The result should feel like a character choosing and following a person, not a detector with a box drawn around every face/person.

## **What you build**

One program that:

1. Read a live laptop or USB camera.  
2. Detects and tracks people, faces, or another clearly defined human target.  
3. Maintains a stable identity for each active track and selects at most one target for attention.  
4. Emits a command at a nominal **30 Hz** containing:  
   * `yaw_deg`  
   * `pitch_deg`  
   * `target_id` or `none`  
   * attention state: `idle`, `engaging`, `engaged`, or `disengaging`  
5. Allows perception to run at its own rate without blocking the command stream.  
6. Produces smooth, speed-limited head motion. Show both the desired target angle and the current commanded angle.  
7. Shows a live debug view containing the camera frame, detections and track IDs, selected target, desired and commanded angles, and attention state.

## **Camera angle model**

The output must be in angles, not normalized image coordinates.

Use one of the following:

* Camera calibration.  
* A known or documented horizontal and vertical field of view.  
* A reasonable approximate pinhole model whose assumptions you clearly state.

For a target point `(u, v)`, a conversion such as the following is sufficient:

`yaw   = atan((u - cx) / fx)`  
`pitch = atan((v - cy) / fy)`

Use positive yaw to the right and positive pitch downward. Define the point you aim at, for example, face center or person-box center, and explain how you obtained or approximated `fx`, `fy`, `cx`, and `cy`.

Full lens-distortion calibration is welcome but not required. This is an aim-geometry exercise, not a camera-calibration assignment.

## **Attention behavior**

Your target-selection policy must be explicit. It should use:

* Persistence so the target does not switch every frame.  
* At least one dynamic cue in addition to simple presence, such as a recent motion, a wave, pose movement, gaze, or audio activity.

A dynamic cue may be simple; this is not an action-recognition challenge.

Use the states as follows:

* `idle`: no active target  
* `engaging`: a target has been selected and the head is moving or commitment is not yet stable  
* `engaged`: target is being held and followed  
* `disengaging`: target was lost or rejected, but the system has not yet returned to idle

Choose and document your own thresholds, timeouts, and switching rules. Long-term person recognition is not required. The expected continuity test is a short occlusion or disappearance of roughly one to two seconds.

## **Demonstration**

Submit one short recording covering the situations below. Keep the debug view visible so the selected target, track identity, attention state, and commanded head motion are understandable.

1. **Presence:** One person enters, remains, and leaves.  
2. **Selection:** Two people are visible and one begins moving or waving more distinctly.  
3. **Speed:** A person crosses the frame quickly.  
4. **Continuity:** The selected person is occluded for one to two seconds and reappears.  
5. **Difficult light:** Low light or strong back light.

The demonstration should show how the system engages, holds, switches, recovers, and lets go. Perfect behavior is not expected; visible limitations are acceptable when the candidate understands them.

## **Written questions**

Answer in no more than one page, based on your implementation.

1. Why did you separate or choose not to separate: the perception, tracking/policy, and command loops? What happens when perception briefly stalls?  
2. How does your target-selection policy prevent rapid switching between people? Under exactly what conditions should it switch or let go?  
3. How do you convert a target in the image into `yaw` and `pitch`? What assumptions does your approach make, and where will it be inaccurate?  
4. How do tracking, smoothing, prediction, and the attention states work together during fast motion or a missed detection? What tradeoff did you make between stability and responsiveness?  
5. What more could you have done if you had more time?

## **Technical freedom**

You may choose:

* Programming language, framework, and libraries  
* Detection, pose, and tracking approach  
* Target-selection policy  
* Filtering, prediction, and control method  
* Thread, process, or asynchronous structure  
* Visualization and packaging

AI-assisted development tools are allowed. You remain responsible for the architecture, behaviour, code, and technical decisions, and should be able to explain and modify the submission.

## **Timebox**

Spend no more than **6–8 hours**. Prefer a smaller working system over a larger incomplete one. State what you completed and what you intentionally cut.

# **Submission**

## **Deliverables**

Submit:

1. **Source code** and dependency declarations.  
2. **Setup and run instructions**: A reviewer should be able to start the system with one clearly documented command.  
3. **One demonstration video**: Approximately 2-4 minutes, covering the six situations described in the Challenge section. The debug view should be visible.  
4. **One concise report**: Maximum two pages, containing:  
   * Brief architecture and data-flow diagram  
   * Camera angle method and target-point definition  
   * Target-selection and switching policy  
   * Tracking, state-machine, smoothing, and prediction choices  
   * Known limitations and intentionally omitted work  
   * Answers to the five written questions

The repository structure and implementation stack are yours to choose.

## **Evaluation areas**

| Area | Weight | What matters |
| :---- | :---- | :---- |
| Attention behavior and target selection | 30% | Sensible engagement, holding, release, and resistance to rapid switching |
| Tracking and continuity | 20% | Stable identity, short-occlusion handling, and appropriate reacquisition |
| System architecture and command behavior | 25% | Perception does not block the command stream; stale results and missed updates are handled deliberately |
| Aim geometry and head control | 15% | Defensible pixel-to-angle conversion and smooth, speed-limited output |
| Code, demonstration, and communication | 10% | Runnable submission, convincing demonstration, clear structure, and ownership of decisions |

