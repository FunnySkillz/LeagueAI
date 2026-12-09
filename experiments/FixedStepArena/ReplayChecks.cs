namespace FixedStepArena;

internal static class ReplayChecks
{
    private static readonly Commands Hold = new(Move.Hold, Move.Hold);

    public static IEnumerable<Snapshot> Trace(Arena arena, bool changed = false)
    {
        yield return arena.State;
        yield return arena.Step(Hold, 1);
        yield return arena.Step(changed ? Hold : new Commands(Move.Left, Move.Right), 1);
        for (int i = 0; i < 6; i++)
            yield return arena.Step(new Commands(Move.Right, Move.Left), 1);
    }

    public static void Run()
    {
        var scenario = new Scenario(16, 8);
        var arena = new Arena(42, scenario);
        var initial = arena.State;
        var baseline = Trace(arena).Select(state => state.Hash()).ToArray();
        int count = 0;

        for (int i = 0; i < 10; i++)
        {
            arena.Reset(42, scenario);
            Require(baseline.SequenceEqual(Trace(arena).Select(state => state.Hash())), "reset replay");
            count++;
        }
        arena.Reset(42, scenario);
        var changed = Trace(arena, changed: true).Select(state => state.Hash()).ToArray();
        Require(baseline.Take(2).SequenceEqual(changed.Take(2)) && baseline[2] != changed[2],
            "changed command first differs at tick 2");
        Require(arena.State.Ended && arena.State.Tick == 8, "tick limit");
        RequireThrows<InvalidOperationException>(() => arena.Step(Hold, 1));
        RequireThrows<ArgumentOutOfRangeException>(() => arena.Reset(42, new Scenario(7, 8)));
        Require(arena.State.Ended, "invalid reset preserves state");

        arena.Reset(42, scenario);
        RequireThrows<ArgumentOutOfRangeException>(() => arena.Step(Hold, 0));
        RequireThrows<ArgumentOutOfRangeException>(() => arena.Step(new Commands((Move)2, Move.Hold), 1));
        Require(Equals(arena.State, initial), "invalid step preserves state");

        var independent = new Arena(42, scenario);
        var left = new Commands(Move.Left, Move.Hold);
        for (int i = 0; i < 4; i++) independent.Step(left, 1);
        Require(arena.Step(left, 4) == independent.State, "batched versus individual ticks");
        Require(arena.State.FirstCell == 0, "wall blocks movement");
        Require(arena.Step(Hold, int.MaxValue).Tick == 8, "overshoot stops at terminal tick");

        var collision = new Arena(42, new Scenario(16, 100));
        while (collision.State.SecondCell - collision.State.FirstCell > 2)
            collision.Step(new Commands(Move.Right, Move.Hold), 1);
        var spaced = collision.State;
        collision.Step(new Commands(Move.Right, Move.Left), 1);
        Require(collision.State.FirstCell == spaced.FirstCell && collision.State.SecondCell == spaced.SecondCell,
            "conflicting destinations are blocked");
        collision.Step(new Commands(Move.Right, Move.Hold), 1);
        var adjacent = collision.State;
        collision.Step(new Commands(Move.Right, Move.Left), 1);
        Require(collision.State.FirstCell == adjacent.FirstCell && collision.State.SecondCell == adjacent.SecondCell,
            "crossing is blocked");
        collision.Step(new Commands(Move.Right, Move.Hold), 1);
        Require(collision.State.FirstCell == adjacent.FirstCell, "occupied cell is blocked");

        Console.WriteLine($"Verified {count} same-process replays and first divergence at tick 2.");
    }

    private static void Require(bool condition, string label)
    {
        if (!condition) throw new InvalidOperationException($"Check failed: {label}");
    }

    private static void RequireThrows<T>(Action action) where T : Exception
    {
        try { action(); }
        catch (T) { return; }
        throw new InvalidOperationException($"Expected {typeof(T).Name}");
    }
}
