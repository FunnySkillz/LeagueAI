using System.Buffers.Binary;
using System.Security.Cryptography;

namespace FixedStepArena;

internal enum Move
{
    Left = -1,
    Hold = 0,
    Right = 1
}

internal readonly record struct Commands(Move First, Move Second);

internal readonly record struct Scenario(int Width, int TickLimit);

internal readonly record struct Snapshot(uint Seed, Scenario Scenario, int Tick, int FirstCell, int SecondCell)
{
    public bool Ended => Tick == Scenario.TickLimit;

    public string Hash()
    {
        // Version 1, seven 32-bit little-endian fields. Ended is derived.
        Span<byte> bytes = stackalloc byte[28];
        BinaryPrimitives.WriteInt32LittleEndian(bytes, 1);
        BinaryPrimitives.WriteUInt32LittleEndian(bytes[4..], Seed);
        BinaryPrimitives.WriteInt32LittleEndian(bytes[8..], Scenario.Width);
        BinaryPrimitives.WriteInt32LittleEndian(bytes[12..], Scenario.TickLimit);
        BinaryPrimitives.WriteInt32LittleEndian(bytes[16..], Tick);
        BinaryPrimitives.WriteInt32LittleEndian(bytes[20..], FirstCell);
        BinaryPrimitives.WriteInt32LittleEndian(bytes[24..], SecondCell);
        return Convert.ToHexString(SHA256.HashData(bytes));
    }
}

internal sealed class Arena
{
    public Arena(uint seed, Scenario scenario) => Reset(seed, scenario);

    public Snapshot State { get; private set; }

    public Snapshot Reset(uint seed, Scenario scenario)
    {
        ArgumentOutOfRangeException.ThrowIfLessThan(scenario.Width, 8);
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(scenario.TickLimit);

        // Fixed unsigned arithmetic keeps spawn selection independent of the runtime's RNG.
        uint firstSample = unchecked(seed * 1664525u + 1013904223u);
        uint secondSample = unchecked(firstSample * 1664525u + 1013904223u);
        uint zone = (uint)(scenario.Width / 4);
        State = new Snapshot(seed, scenario, 0,
            1 + (int)((firstSample >> 16) % zone),
            scenario.Width - 2 - (int)((secondSample >> 16) % zone));
        return State;
    }

    public Snapshot Step(Commands commands, int ticks)
    {
        ArgumentOutOfRangeException.ThrowIfNegativeOrZero(ticks);
        if (!Enum.IsDefined(commands.First) || !Enum.IsDefined(commands.Second))
            throw new ArgumentOutOfRangeException(nameof(commands));
        if (State.Ended)
            throw new InvalidOperationException("Reset the arena before stepping a finished episode.");

        int ticksToRun = Math.Min(ticks, State.Scenario.TickLimit - State.Tick);
        for (int i = 0; i < ticksToRun; i++)
        {
            int first = Math.Clamp(State.FirstCell + (int)commands.First, 0, State.Scenario.Width - 1);
            int second = Math.Clamp(State.SecondCell + (int)commands.Second, 0, State.Scenario.Width - 1);

            // Same destination or a direct swap leaves both entities in place.
            if (first == second || (first == State.SecondCell && second == State.FirstCell))
            {
                first = State.FirstCell;
                second = State.SecondCell;
            }
            State = State with { Tick = State.Tick + 1, FirstCell = first, SecondCell = second };
        }
        return State;
    }
}
