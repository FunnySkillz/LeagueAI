using FixedStepArena;

if (args is ["check"])
{
    ReplayChecks.Run();
    Console.WriteLine("Fixed-step checks passed.");
    return 0;
}

if (args is ["trace"] or ["trace", "--changed"])
{
    var arena = new Arena(42, new Scenario(16, 8));
    foreach (Snapshot state in ReplayChecks.Trace(arena, args.Length == 2))
        Console.WriteLine(FormattableString.Invariant($"{state.Tick} {state.Hash()}"));
    return 0;
}

Console.Error.WriteLine("Usage: FixedStepArena check | trace [--changed]");
return 2;
