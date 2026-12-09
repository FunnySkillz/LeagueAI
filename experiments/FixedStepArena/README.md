# Fixed-step arena replay spike

This original offline experiment uses two generic entities on a one-dimensional integer grid. It targets .NET 9 and runs with the standard library. The project is a test of the replay contract for MS-R07.

- `Reset(seed, scenario)` computes spawn cells using fixed unsigned arithmetic and sets the clock to tick zero.
- `Step(commands, ticks)` applies paired left, right or hold commands for an explicit tick budget. Moves are simultaneous. Walls, shared destinations and direct swaps block movement. The episode ends at the scenario's tick limit.
- Each immutable snapshot hashes a versioned, little-endian representation of the seed, scenario, tick and positions. The simulation reads no wall clock.

From the repository root, with the .NET 9 SDK and PowerShell installed:

```powershell
pwsh -NoProfile -File experiments/FixedStepArena/verify.ps1
```

The verifier builds Release, checks collision and tick behavior, replays the same command sequence after ten resets, then compares a baseline process with ten new processes. A deliberately changed second command must produce the first different snapshot at tick 2.

## Result

On Windows with .NET SDK 9.0.318, Release built with zero warnings and zero errors. All ten in-process reset replays and all ten fresh-process replays matched the baseline. The changed command first diverged at tick 2 in both verification paths. These observations cover the checked scenario and runtime.

The prototype has a narrow scope. The next comparison should exercise additional scenarios and another runtime, then define the smallest observation, action and termination contract needed for an agent. The production simulator choice remains open.
