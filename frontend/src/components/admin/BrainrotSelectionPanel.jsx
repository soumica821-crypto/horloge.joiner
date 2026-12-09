
import { useEffect, useMemo, useState } from "react";
import { api } from "@/lib/api";
import { Card, saveSettings } from "@/components/admin/shared";

const DIVISIONS = [
  { id: "king", label: "King" },
  { id: "slave", label: "Slave" },
  { id: "russian", label: "Russian" },
];

const TIERS = [
  { id: "og", label: "OG" },
  { id: "peak", label: "Peak" },
  { id: "high", label: "High" },
  { id: "mid", label: "Mid" },
  { id: "low", label: "Low" },
];

const createEmptySelection = () => ({
  king: { og: [], peak: [], high: [], mid: [], low: [] },
  slave: { og: [], peak: [], high: [], mid: [], low: [] },
  russian: { og: [], peak: [], high: [], mid: [], low: [] },
});

const normalizeSelection = (saved = {}) => {
  const result = createEmptySelection();

  for (const division of DIVISIONS) {
    for (const tier of TIERS) {
      const names = saved?.[division.id]?.[tier.id];
      if (Array.isArray(names)) {
        result[division.id][tier.id] = [...new Set(names)];
      }
    }
  }

  return result;
};

export default function BrainrotSelectionPanel({ o, reload }) {
  const [brainrots, setBrainrots] = useState([]);
  const [selected, setSelected] = useState(() =>
    normalizeSelection(o.settings?.division_brainrot_tiers)
  );
  const [division, setDivision] = useState("king");
  const [tier, setTier] = useState("og");
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/brainrots")
      .then((r) => setBrainrots(r.data.brainrots || []))
      .catch(() => setBrainrots([]))
      .finally(() => setLoading(false));
  }, []);

  const filtered = useMemo(() => {
    return brainrots.filter((b) =>
      b.name.toLowerCase().includes(search.toLowerCase())
    );
  }, [brainrots, search]);

  const currentSelection = selected[division][tier];

  const toggle = (name) => {
    setSelected((previous) => {
      const current = previous[division][tier];
      const updated = current.includes(name)
        ? current.filter((x) => x !== name)
        : [...current, name];

      return {
        ...previous,
        [division]: {
          ...previous[division],
          [tier]: updated,
        },
      };
    });
  };

  const totalSelected = currentSelection.length;

  if (loading) {
    return <div className="text-zinc-500">Loading Brainrots…</div>;
  }

  return (
    <div className="space-y-6">
      <Card title="Manual Brainrot Selection">
        <p className="mb-5 text-sm text-zinc-400">
          Select a division and a tier, then choose exactly which Brainrots
          should appear in that category. No automatic price-based assignment.
        </p>

        <div className="mb-5">
          <div className="mb-2 text-sm font-semibold">Division</div>
          <div className="flex flex-wrap gap-2">
            {DIVISIONS.map((item) => (
              <button
                key={item.id}
                onClick={() => setDivision(item.id)}
                className={`rounded-xl border px-4 py-2 text-sm font-semibold ${
                  division === item.id
                    ? "border-pink-500 bg-pink-500/20 text-pink-400"
                    : "border-white/10 bg-white/[0.03]"
                }`}
              >
                {item.label}
              </button>
            ))}
          </div>
        </div>

        <div className="mb-5">
          <div className="mb-2 text-sm font-semibold">Tier</div>
          <div className="flex flex-wrap gap-2">
            {TIERS.map((item) => (
              <button
                key={item.id}
                onClick={() => setTier(item.id)}
                className={`rounded-xl border px-4 py-2 text-sm font-semibold ${
                  tier === item.id
                    ? "border-pink-500 bg-pink-500/20 text-pink-400"
                    : "border-white/10 bg-white/[0.03]"
                }`}
              >
                {item.label}
              </button>
            ))}
          </div>
        </div>

        <div className="mb-4 rounded-xl border border-white/10 bg-white/[0.03] p-4">
          <div className="font-semibold">
            {DIVISIONS.find((x) => x.id === division)?.label} /{" "}
            {TIERS.find((x) => x.id === tier)?.label}
          </div>
          <div className="mt-1 text-sm text-zinc-400">
            {totalSelected} Brainrot(s) selected
          </div>
        </div>

        <input
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Search a Brainrot..."
          className="mb-4 w-full rounded-xl border border-white/10 bg-black/40 px-4 py-3 outline-none"
        />

        <div className="mb-3 text-xs text-zinc-500">
          {filtered.length} Brainrots found
        </div>

        <div className="max-h-[550px] space-y-2 overflow-y-auto">
          {filtered.map((brainrot) => {
            const checked = currentSelection.includes(brainrot.name);

            return (
              <label
                key={brainrot.name}
                className="flex cursor-pointer items-center justify-between gap-3 rounded-xl border border-white/5 bg-white/[0.02] p-4 hover:bg-white/[0.05]"
              >
                <span className="font-medium">{brainrot.name}</span>
                <input
                  type="checkbox"
                  checked={checked}
                  onChange={() => toggle(brainrot.name)}
                  className="h-5 w-5 accent-[#FF2A85]"
                />
              </label>
            );
          })}

          {filtered.length === 0 && (
            <div className="py-8 text-center text-sm text-zinc-500">
              No Brainrots found.
            </div>
          )}
        </div>

        <div className="mt-6 rounded-xl border border-white/10 p-4">
          <div className="mb-3 font-semibold">Selection overview</div>
          {DIVISIONS.map((item) => (
            <div key={item.id} className="mb-4 last:mb-0">
              <div className="mb-2 text-sm font-semibold">{item.label}</div>
              <div className="flex flex-wrap gap-2">
                {TIERS.map((t) => (
                  <span
                    key={t.id}
                    className="rounded-lg border border-white/10 px-2 py-1 text-xs text-zinc-400"
                  >
                    {t.label}: {selected[item.id][t.id].length}
                  </span>
                ))}
              </div>
            </div>
          ))}
        </div>

        <button
          onClick={() =>
            saveSettings(
              { division_brainrot_tiers: selected },
              reload
            )
          }
          className="btn-primary mt-6 w-full rounded-xl px-5 py-3 font-semibold"
        >
          Save Brainrot Selections
        </button>
      </Card>
    </div>
  );
}
