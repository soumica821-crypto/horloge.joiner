
import { useEffect, useMemo, useState } from "react";
import { api } from "@/lib/api";
import { Card, saveSettings } from "@/components/admin/shared";

const DIVISIONS = [
  { id: "king", label: "King" },
  { id: "slave", label: "Slave" },
  { id: "russian", label: "Russian" },
];

export default function BrainrotSelectionPanel({ o, reload }) {
  const [brainrots, setBrainrots] = useState([]);
  const [selected, setSelected] = useState({
    king: [],
    slave: [],
    russian: [],
  });
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    api.get("/brainrots")
      .then((r) => setBrainrots(r.data.brainrots || []))
      .catch(() => setBrainrots([]))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    setSelected({
      king: o.settings?.division_brainrots?.king || [],
      slave: o.settings?.division_brainrots?.slave || [],
      russian: o.settings?.division_brainrots?.russian || [],
    });
  }, [o.settings]);

  const filtered = useMemo(() => {
    return brainrots.filter((b) =>
      b.name.toLowerCase().includes(search.toLowerCase())
    );
  }, [brainrots, search]);

  const toggle = (division, name) => {
    setSelected((previous) => ({
      ...previous,
      [division]: previous[division].includes(name)
        ? previous[division].filter((x) => x !== name)
        : [...previous[division], name],
    }));
  };

  if (loading) {
    return <div className="text-zinc-500">Loading Brainrots…</div>;
  }

  return (
    <div className="space-y-6">
      <Card title="Manual Brainrot Selection">
        <p className="mb-4 text-sm text-zinc-400">
          Choose which Brainrots are allowed in each division.
          The same Brainrot can belong to multiple divisions.
        </p>

        <input
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Search a Brainrot..."
          className="mb-5 w-full rounded-xl border border-white/10 bg-black/40 px-4 py-3 outline-none"
        />

        <div className="mb-4 text-xs text-zinc-500">
          {filtered.length} Brainrots found
        </div>

        <div className="space-y-3">
          {filtered.map((brainrot) => (
            <div
              key={brainrot.name}
              className="rounded-2xl border border-white/5 bg-white/[0.02] p-4"
            >
              <div className="mb-3 font-semibold">
                {brainrot.name}
              </div>

              <div className="flex flex-wrap gap-5">
                {DIVISIONS.map((division) => (
                  <label
                    key={division.id}
                    className="flex items-center gap-2 text-sm"
                  >
                    <input
                      type="checkbox"
                      checked={selected[division.id].includes(brainrot.name)}
                      onChange={() => toggle(division.id, brainrot.name)}
                      className="accent-[#FF2A85]"
                    />
                    {division.label}
                  </label>
                ))}
              </div>
            </div>
          ))}
        </div>

        <div className="mt-6 grid gap-3 sm:grid-cols-3">
          {DIVISIONS.map((division) => (
            <div
              key={division.id}
              className="rounded-xl border border-white/10 p-3 text-center"
            >
              <div className="font-semibold">{division.label}</div>
              <div className="mt-1 text-sm text-zinc-400">
                {selected[division.id].length} selected
              </div>
            </div>
          ))}
        </div>

        <button
          onClick={() =>
            saveSettings({ division_brainrots: selected }, reload)
          }
          className="btn-primary mt-6 w-full rounded-xl px-5 py-3 font-semibold"
        >
          Save Brainrot Selections
        </button>
      </Card>
    </div>
  );
}
