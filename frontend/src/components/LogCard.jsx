
import { Lock, ExternalLink, Copy } from "lucide-react";
import { toast } from "sonner";
import BrainrotImg from "@/components/BrainrotImg";
import { timeAgo, robloxJoinUrl } from "@/lib/format";

const DIVISION_META = {
  promax: {
    label: "Promax",
    color: "#FFD700",
  },
  midlight: {
    label: "Midlight",
    color: "#3498DB",
  },
  farmer: {
    label: "Farmer",
    color: "#2ECC71",
  },
};

const MUT_COLORS = {
  Gold: "#FFD54A",
  Diamond: "#7FE3FF",
  Rainbow: "#ff7ad9",
  Lava: "#FF7A2A",
  Galaxy: "#9b7bff",
  Divine: "#fff3a6",
  Cursed: "#ff4b4b",
  Radioactive: "#7dff6a",
  Candy: "#ff8fd1",
  Bloodrot: "#d81b3c",
  "Yin-Yang": "#e5e5e5",
};

export const MutationBadge = ({ m }) => (
  <span
    className="rounded-md px-1.5 py-0.5 text-[10px] font-bold uppercase tracking-wider"
    style={{
      color: MUT_COLORS[m] || "#a0a0ab",
      background: `${MUT_COLORS[m] || "#a0a0ab"}1f`,
    }}
  >
    {m}
  </span>
);

export const CompactLog = ({ log }) => (
  <div
    className="glass flex items-center gap-4 rounded-2xl p-4 fade-up"
    data-testid="history-log-card"
  >
    <BrainrotImg src={log.image} name={log.name} size={60} />

    <div className="min-w-0">
      <div className="truncate font-semibold">{log.name}</div>

      <div className="mt-1 flex items-center gap-2">
        <span className="font-semibold text-emerald-400">
          {(log.value_text || "?").replace("/s", "")}
        </span>

        <MutationBadge m={log.mutation} />
      </div>

      <div className="mt-1 text-xs text-zinc-500">
        {timeAgo(log.created_at)}
      </div>
    </div>
  </div>
);


export default function LogRow({ log, fresh }) {
  const divisions = Array.isArray(log.allowed_divisions)
    ? log.allowed_divisions
    : log.division
      ? [log.division]
      : [];

  const visibleDivisions = divisions
    .map((key) => DIVISION_META[key])
    .filter(Boolean);

  const mainDivision =
    visibleDivisions[0] || {
      label: "Unknown",
      color: "#a0a0ab",
    };

  const brainrots =
    Array.isArray(log.brainrots) && log.brainrots.length
      ? log.brainrots
      : [log];

  const best = brainrots[0];

  const copy = async () => {
    if (!log.job_id) return;

    try {
      await navigator.clipboard.writeText(log.job_id);
      toast.success("Job ID copied");
    } catch {
      toast.error("Unable to copy Job ID");
    }
  };

  return (
    <div
      data-testid="live-log-item"
      className={`glass relative overflow-hidden rounded-2xl p-4 ${
        fresh ? "flash-new" : ""
      }`}
    >
      <span
        className="absolute left-0 top-0 h-full w-1"
        style={{
          background: mainDivision.color,
          boxShadow: `0 0 18px ${mainDivision.color}`,
        }}
      />

      <div className="flex flex-wrap items-center gap-4">
        <BrainrotImg src={best.image} name={best.name} size={60} />

        <div className="min-w-0 flex-1">
          <div className="text-xs font-bold uppercase tracking-widest text-amber-400">
            Best Brainrot
          </div>

          <div className="mt-1 truncate font-semibold">
            {best.name}
          </div>

          <div className="mt-1 flex flex-wrap items-center gap-2">
            {best.mutation && (
              <MutationBadge m={best.mutation} />
            )}

            <span className="font-display font-bold text-emerald-400">
              {best.value_text || "?"}
            </span>
          </div>

          <div className="mt-1 text-xs text-zinc-500">
            {brainrots.length} different Brainrots ·{" "}
            {log.players ?? "?"}/8 players ·{" "}
            {timeAgo(log.created_at)}
          </div>
        </div>

        <div className="flex flex-wrap gap-1">
          {visibleDivisions.map((division, index) => (
            <span
              key={divisions[index]}
              className="text-[11px] font-bold uppercase tracking-widest"
              style={{ color: division.color }}
            >
              {division.label}
            </span>
          ))}
        </div>
      </div>

      <div className="my-4 border-t border-white/10" />

      <div className="mb-2 text-xs font-bold uppercase tracking-widest text-zinc-400">
        All Brainrots found
      </div>

      <div className="space-y-2">
        {brainrots.map((item, index) => (
          <div
            key={`${item.name}-${item.mutation}-${index}`}
            className="flex flex-wrap items-center justify-between gap-2 rounded-xl bg-white/[0.03] px-3 py-2"
          >
            <div className="flex min-w-0 flex-wrap items-center gap-2">
              <span className="text-xs text-zinc-500">
                {index + 1}.
              </span>

              <span className="truncate text-sm font-medium">
                {item.count > 1 ? `${item.count}x ` : ""}
                {item.name}
              </span>

              {item.mutation && (
                <MutationBadge m={item.mutation} />
              )}
            </div>

            <span className="text-sm font-semibold text-emerald-400">
              {item.value_text || "?"}
            </span>
          </div>
        ))}
      </div>

      <div className="mt-4 flex justify-end gap-2">
        {log.locked ? (
          <div
            className="flex items-center gap-1.5 rounded-xl border border-white/10 px-3 py-2 text-xs text-zinc-500"
            data-testid="log-locked"
          >
            <Lock className="h-3.5 w-3.5" />
            Locked
          </div>
        ) : (
          <>
            <button
              onClick={copy}
              data-testid="log-copy-jobid-btn"
              className="btn-ghost rounded-xl p-2.5"
              title="Copy job id"
            >
              <Copy className="h-4 w-4" />
            </button>

            <a
              href={robloxJoinUrl(log.place_id, log.job_id)}
              data-testid="log-join-btn"
              className="btn-primary flex items-center gap-1.5 rounded-xl px-4 py-2 text-sm font-semibold"
            >
              <ExternalLink className="h-4 w-4" />
              Join
            </a>
          </>
        )}
      </div>
    </div>
  );
}
