# LAIF state-update demonstration

This code illustrates four walking/standing state-update rules used when LiDAR input is unavailable. The example uses synthetic scores to demonstrate the rules.

## Run

Use Python 3. No third-party packages are required.

```bash
python demo_replay.py
```

State 0 denotes standing and state 1 denotes walking. All four strategies start from the same pre-outage state. Hold Previous retains this state. Direct ISAC uses a score threshold of 0.50. Dual Threshold uses 0.45 and 0.55 and holds the current state between them. Two-sweep confirmation switches state only after two consecutive votes for the new state.

The output gives the state from each rule at each sweep. In the supplied example, the first walking vote is followed by a standing vote, and two-sweep confirmation keeps the standing state. The final two walking votes trigger a switch. The example demonstrates implementation behavior using synthetic inputs. Published replay statistics use the experimental inputs described in the manuscript.
