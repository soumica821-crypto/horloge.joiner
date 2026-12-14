
import { useEffect, useMemo, useState } from "react";
import { api } from "@/lib/api";
import { Card, saveSettings } from "@/components/admin/shared";

const DIVISIONS = [
  { id: "promax", label: "Promax" },
  { id: "midlight", label: "Midlight" },
  { id: "farmer", label: "Farmer" },
];

const createEmptySelection = () => ({
  promax: [],
  midlight: [],
  farmer: [],
});

const normalizeSelection = (saved = {}) => {
  const result = createEmptySelection();

  const mapping = {
    king: "promax",
    slave: "midlight",
    russian: "farmer",
  };

  for (const [oldId, newId] of Object.entries(mapping)) {
    if (Array.isArray(saved[oldId])) {
      result[newId].push(...saved[oldId]);
    }
  }

  for (const division of DIVISIONS) {
    const names = saved?.[division.id];

    if (Array.isArray(names)) {
      result[division.id].push(...names);
    }

    result[division.id] = [...new Set(result[division.id])];
  }

  return result;
};

export default function BrainrotSelectionPanel({ o, reload }) {
  const [brainrots, setBrainrots] = useState([]);

  const [selected, setSelected] = useState(() =>
    normalizeSelection(o.settings?.division_brainrots)
  );

  const [division, setDivision] = useState("promax");
  const [search, setSearch] = useState("");
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  // Ne détecte que les vrais changements des paramètres sauvegardés.
  const savedSelectionKey = JSON.stringify(
    o.settings?.division_brainrots ?? {}
  );

  useEffect(() => {
    setSelected(
      normalizeSelection(JSON.parse(savedSelectionKey))
    );
  }, [savedSelectionKey]);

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

  const currentSelection = selected[division] || [];

  const toggle = (name) => {
    setSelected((previous) => {
      const current = previous[division] || [];

      const updated = current.includes(name)
        ? current.filter((x) => x !== name)
        : [...current, name];

      return {
        ...previous,
        [division]: updated,
      };
    });
  };

  const handleSave = async () => {
    if (saving) return;

    setSaving(true);

    // Copie de la sélection au moment du clic.
    const selectionToSave = {
      promax: [...selected.promax],
      midlight: [...selected.midlight],
      farmer: [...selected.farmer],
    };

    try {
      await saveSettings(
        { division_brainrots: selectionToSave },
        reload
      );
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return <div className="text-zinc-500">Loading Brainrots…</div>;
  }

  return (
    <div className="space-y-6">
      <Card title="Manual Brainrot Selection">
        <p className="mb-5 text-sm text-zinc-400">
          Choose a division and select the Brainrots that should appear
          in its live logs. Each division has its own independent selection.
        </p>

        <div className="mb-5">
          <div className="mb-2 text-sm font-semibold">Division</div>

          <div className="flex flex-wrap gap-2">
            {DIVISIONS.map((item) => (
              <button
                key={item.id}
                type="button"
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

        <div className="mb-5 rounded-xl border border-white/10 bg-white/[0.03] p-4">
          <div className="font-semibold">
            {DIVISIONS.find((x) => x.id === division)?.label}
          </div>

          <div className="mt-1 text-sm text-zinc-400">
            {currentSelection.length} Brainrot(s) selected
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
                  className="h-5 w-5 accent-[#FFD700]"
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
              <div className="mb-2 text-sm font-semibold">
                {item.label}
              </div>

              <div className="text-xs text-zinc-400">
                {selected[item.id].length} Brainrot(s) selected
              </div>
            </div>
          ))}
        </div>

        <button
          type="button"
          onClick={handleSave}
          disabled={saving}
          className="btn-primary mt-6 w-full rounded-xl px-5 py-3 font-semibold disabled:opacity-50"
        >
          {saving ? "Saving..." : "Save Brainrot Selections"}
        </button>
      </Card>
    </div>
  );
}
